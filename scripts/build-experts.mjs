#!/usr/bin/env node
import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { parseArgs } from "node:util";
import zlib from "node:zlib";

/**
 * 专家团打包脚本。
 *
 * 入口是 experts/<team-id>/plugin.json，目录内其余文件按包根目录原样收进 ZIP：
 *   plugin.json（可声明 extra 展示字段，见下）、agents/*.md、workflow.md、settings.json、
 *   可选 .mcp.json / README.md / LICENSE / NOTICE 等（avatars/ 保留在仓库作为新 COS 桶上传源，不打进 ZIP）。
 *
 * 技能两种来源（可同时存在，重名报错）：
 *   1. plugin.json 的 `skills: ["skill-name"]`：按名字引用仓库根目录的技能目录，
 *      打包时剥离该字段（AGH 的 plugin.json.skills 是组件路径，不能写名字）。
 *   2. 源目录已内嵌 experts/<team-id>/skills/<skill-name>/，直接收进包内 skills/。
 *
 * 单专家目录由文档站现有的单专家流程打包，这里仅校验和打包团队。
 * 默认输出 dist/experts/<team-id>-<version>.zip。可用 --output-dir 指定输出目录。
 * 打包限制与校验逐条对齐 agh-code：
 *   packages/package-manager/src/expert-package.ts（团队格式、人格、workflow、settings）
 *   packages/package-manager/src/plugin-archives.ts（ZIP 安全解压）
 * 校验失败（内容问题）退出码 2；其他内部错误退出码 1；成功退出码 0。
 *
 * 同一份输入必须产出完全相同的字节：固定时间戳、权限位与条目排序。
 */

const REPO_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const EXPERTS_DIR = path.join(REPO_ROOT, "experts");
const { values } = parseArgs({ options: { "output-dir": { type: "string" } } });
const DIST_DIR = path.resolve(values["output-dir"] ?? path.join(REPO_ROOT, "dist", "experts"));

const MIB = 1024 * 1024;
const MAX_ARCHIVE_BYTES = 60 * MIB;
const MAX_EXPANDED_BYTES = 80 * MIB;
const MAX_FILE_BYTES = 10 * MIB;
const MAX_ENTRIES = 2000;
const MAX_PATH_DEPTH = 16;

// 对齐 agh-code expert-package.ts / expert-team schema
const SYSTEM_PROMPT_APPEND_MAX = 8192;
const MAX_TEAM_CONTENT_BYTES = 64 * 1024;
const MAX_AGENT_FILE_BYTES = 256 * 1024;
const MAX_SETTINGS_FILE_BYTES = 16 * 1024;
const MAX_MCP_FILE_BYTES = 16 * 1024;
const MAX_MEMBERS = 8;
const MIN_MEMBERS = 3;
const MAX_MCP_SERVERS = 16;

const SLUG_RE = /^[a-z0-9][a-z0-9._-]{0,63}$/;
const AGENT_PATH_RE = /^\.\/agents\/[A-Za-z0-9._-]+(?:\/[A-Za-z0-9._-]+)*\.md$/;
const SEMVER_RE = /^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$/;
const LICENSE_RE = /^[A-Za-z0-9][A-Za-z0-9.-]*$/;
const MCP_ID_RE = /^[A-Za-z0-9][A-Za-z0-9_.-]{0,127}$/;

const EXECUTION_FRONTMATTER_KEYS = new Set([
  "tools",
  "allowed-tools",
  "allowedTools",
  "model",
  "permission",
  "permissions",
  "hooks",
  "mcpServers",
]);
const TEAM_FRONTMATTER_KEYS = new Set(["skills", "mcp", "mcp-servers"]);

// multi-perspective 分支：沿用一期约束。
const TEAM_SETTINGS_REQUIRED = {
  mode: "multi-perspective",
  allowSubagents: false,
  allowParallel: false,
  maxConcurrency: 1,
  maxSubagents: 0,
};
const TEAM_SETTINGS_RANGES = {
  maxRounds: { min: 1, max: 10000 },
  timeoutMs: { min: 1, max: 86400000 },
  maxRetries: { min: 0, max: 100 },
  budget: { min: 1, max: 1000000000 },
};

// multi-agent 分支：对齐 agh-code extension-manifest.json ExpertTeamSettings 与 expert-team.ts。
// maxRounds / budget 不属于该分支，出现时按未知字段报错。
const MULTI_AGENT_SETTINGS_REQUIRED = {
  mode: "multi-agent",
  allowSubagents: true,
  allowNestedSubagents: false,
};
const MULTI_AGENT_SETTINGS_KEYS = new Set([
  ...Object.keys(MULTI_AGENT_SETTINGS_REQUIRED),
  "allowParallel",
  "maxConcurrency",
  "maxSubagents",
  "memberPolicies",
  "timeoutMs",
  "maxRetries",
]);
const MULTI_AGENT_MEMBER_POLICIES_MIN = 2;
const MULTI_AGENT_MEMBER_POLICIES_MAX = 7;
const MEMBER_POLICY_KEYS = new Set(["memberId", "skills", "tools"]);
const MEMBER_POLICY_SKILLS_MAX = 8;
const MEMBER_POLICY_SKILL_MAX_LENGTH = 128;
// 对齐 expert-team.ts：短名不含空白、控制字符、冒号与路径分隔符。
const MEMBER_POLICY_SKILL_RE = /^[^\s\u0000-\u001f\u007f:/\\]+$/;

// 固定 1980-01-01 00:00:00（DOS 日期原点）与固定权限位：
// 同一份输入必须产出完全相同的字节，重跑 sha256 不变。
const FIXED_DOS_DATE = (0 << 9) | (1 << 5) | 1;
const FIXED_DOS_TIME = 0;
const FIXED_FILE_MODE = 0o100644;

const SKIPPED_NAMES = new Set([".DS_Store", "Thumbs.db"]);

const problems = [];

function record(teamId, message) {
  problems.push(`[${teamId}] ${message}`);
}

function compareNames(a, b) {
  return a < b ? -1 : a > b ? 1 : 0;
}

function humanSize(bytes) {
  if (bytes >= MIB) return `${(bytes / MIB).toFixed(2)} MiB`;
  if (bytes >= 1024) return `${(bytes / 1024).toFixed(1)} KiB`;
  return `${bytes} B`;
}

function isRecord(value) {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

function hasControlCharacter(value) {
  for (const character of value) {
    const code = character.codePointAt(0) ?? 0;
    if (code < 0x20 || code === 0x7f) return true;
  }
  return false;
}

// ------------------------------ 清单校验 ------------------------------

const CONTENT_LOCALES = ['en', 'zh-CN', 'zh-Hant', 'es', 'ko', 'ja', 'id', 'th', 'ms', 'vi', 'pt', 'fr', 'tr', 'hi', 'fil'];

function checkLocalized(teamId, field, value, limit) {
  if (!isRecord(value)) {
    record(teamId, `"${field}" must be a localized object { en, "zh-CN" }`);
    return null;
  }
  const en = value.en;
  const zhRaw = value["zh-CN"] ?? value.zh;
  if (typeof en !== "string" || !en.trim() || en.length > limit) {
    record(teamId, `"${field}.en" must be a non-empty string of at most ${limit} characters`);
    return null;
  }
  if (zhRaw !== undefined && (typeof zhRaw !== "string" || !zhRaw.trim() || zhRaw.length > limit)) {
    record(teamId, `"${field}.zh-CN" must be a non-empty string of at most ${limit} characters`);
    return null;
  }
  const result = { en: en.trim() };
  if (zhRaw !== undefined) result["zh-CN"] = zhRaw.trim();
  for (const locale of CONTENT_LOCALES) {
    if (locale === "en" || locale === "zh-CN") continue;
    const rawValue = value[locale];
    if (rawValue === undefined || rawValue === null) continue;
    if (typeof rawValue !== "string" || !rawValue.trim() || rawValue.length > limit) {
      record(teamId, `"${field}.${locale}" must be a non-empty string of at most ${limit} characters`);
      return null;
    }
    result[locale] = rawValue.trim();
  }
  return result;
}

function checkLocalizedList(teamId, field, value, limit, min, max) {
  if (!Array.isArray(value) || value.length < min || value.length > max) {
    record(teamId, `"${field}" must be a list of ${min} to ${max} localized entries`);
    return null;
  }
  const out = [];
  for (const [index, item] of value.entries()) {
    const checked = checkLocalized(teamId, `${field}[${index}]`, item, limit);
    if (!checked) return null;
    out.push(checked);
  }
  return out;
}

function checkAgentPath(teamId, field, value) {
  if (
    typeof value !== "string" ||
    !value.startsWith("./") ||
    value.length > 256 ||
    hasControlCharacter(value) ||
    /[\\:]/.test(value) ||
    !value.endsWith(".md")
  ) {
    record(teamId, `"${field}" must be a contained ./relative .md path`);
    return null;
  }
  const parts = value.slice(2).replace(/\/$/, "").split("/");
  if (parts.some((part) => !part || part === "." || part === "..")) {
    record(teamId, `"${field}" must not contain empty, "." or ".." segments`);
    return null;
  }
  return `./${parts.join("/")}`;
}

function checkAvatar(teamId, field, value) {
  if (value === undefined) return undefined;
  if (typeof value !== "string" || !value.trim() || value.length > 512 || hasControlCharacter(value)) {
    record(teamId, `"${field}" must be a non-empty string of at most 512 characters without control characters`);
    return null;
  }
  return value.trim();
}

function checkMcps(teamId, value) {
  if (value === undefined) return undefined;
  if (!Array.isArray(value) || value.length > 16) {
    record(teamId, '"mcps" must be a list of at most 16 market ids');
    return null;
  }
  const ids = [];
  for (const item of value) {
    if (typeof item !== "string" || !MCP_ID_RE.test(item)) {
      record(teamId, `"mcps" contains an invalid market id: ${JSON.stringify(item)}`);
      return null;
    }
    if (!ids.includes(item)) ids.push(item);
  }
  return ids;
}

function checkPlugin(teamId, dirName, raw) {
  if (!isRecord(raw)) {
    record(teamId, "plugin.json must be a JSON object");
    return null;
  }
  let ok = true;

  if (typeof raw.name !== "string" || !SLUG_RE.test(raw.name)) {
    record(teamId, '"name" must match ^[a-z0-9][a-z0-9._-]{0,63}$');
    ok = false;
  } else if (raw.name !== dirName) {
    record(teamId, `"name" (${raw.name}) must equal the directory name (${dirName})`);
    ok = false;
  }

  if (typeof raw.version !== "string" || !SEMVER_RE.test(raw.version)) {
    record(teamId, '"version" must be a stable three-part semver such as 1.0.0');
    ok = false;
  }

  if (raw.license !== undefined) {
    const terms = typeof raw.license === "string" ? raw.license.trim().split(" AND ") : [];
    if (
      typeof raw.license !== "string" ||
      raw.license.length > 64 ||
      terms.some((term) => !LICENSE_RE.test(term))
    ) {
      record(teamId, '"license" must be an SPDX-like identifier list of at most 64 characters');
      ok = false;
    }
  }

  if (raw.expertType !== "team") {
    record(teamId, '"expertType" must be "team" (this packer only builds expert team packages: multi-perspective and multi-agent)');
    ok = false;
  }

  if (typeof raw.agentName !== "string" || !SLUG_RE.test(raw.agentName)) {
    record(teamId, '"agentName" must match ^[a-z0-9][a-z0-9._-]{0,63}$');
    ok = false;
  }

  let agents = [];
  if (!Array.isArray(raw.agents) || raw.agents.length === 0 || raw.agents.length > 64) {
    record(teamId, '"agents" must list 1 to 64 contained ./agents/*.md paths');
    ok = false;
  } else {
    for (const [index, item] of raw.agents.entries()) {
      const checked = checkAgentPath(teamId, `agents[${index}]`, item);
      if (!checked) {
        ok = false;
        continue;
      }
      if (!AGENT_PATH_RE.test(checked)) {
        record(teamId, `"agents[${index}]" must be a file under ./agents/: ${checked}`);
        ok = false;
        continue;
      }
      agents.push(checked);
    }
    if (new Set(agents).size !== agents.length) {
      record(teamId, '"agents" must not contain duplicate paths');
      ok = false;
    }
  }

  if (!checkLocalized(teamId, "displayName", raw.displayName, 64)) ok = false;
  if (!checkLocalized(teamId, "profession", raw.profession, 64)) ok = false;
  if (!checkLocalized(teamId, "description", raw.description ?? raw.displayDescription, 512)) ok = false;
  const tags = checkLocalizedList(teamId, "tags", raw.tags, 24, 1, 6);
  if (!tags) ok = false;
  const quickPrompts = checkLocalizedList(teamId, "quickPrompts", raw.quickPrompts, 512, 1, 3);
  if (!quickPrompts) ok = false;
  const defaultInitPrompt = checkLocalized(teamId, "defaultInitPrompt", raw.defaultInitPrompt, 512);
  if (!defaultInitPrompt) ok = false;
  if (quickPrompts && defaultInitPrompt && defaultInitPrompt.en !== quickPrompts[0].en) {
    record(teamId, '"defaultInitPrompt.en" must equal "quickPrompts[0].en"');
    ok = false;
  }

  if (checkAvatar(teamId, "avatar", raw.avatar) === null) ok = false;
  if (
    raw.categoryId !== undefined &&
    (typeof raw.categoryId !== "string" || !SLUG_RE.test(raw.categoryId))
  ) {
    record(teamId, '"categoryId" must match ^[a-z0-9][a-z0-9._-]{0,63}$');
    ok = false;
  }
  if (checkMcps(teamId, raw.mcps) === null) ok = false;

  // teamInfo / members
  let teamInfo = null;
  if (!isRecord(raw.teamInfo)) {
    record(teamId, '"teamInfo" is required for team packages');
    ok = false;
  } else {
    const leadAgent = raw.teamInfo.leadAgent;
    const memberAgents = raw.teamInfo.memberAgents ?? [];
    if (typeof leadAgent !== "string" || !SLUG_RE.test(leadAgent)) {
      record(teamId, '"teamInfo.leadAgent" must be an agent slug');
      ok = false;
    } else if (leadAgent !== raw.agentName) {
      record(teamId, '"teamInfo.leadAgent" must equal "agentName"');
      ok = false;
    }
    if (
      !Array.isArray(memberAgents) ||
      memberAgents.length > 64 ||
      memberAgents.some((name) => typeof name !== "string" || !SLUG_RE.test(name)) ||
      new Set(memberAgents).size !== memberAgents.length
    ) {
      record(teamId, '"teamInfo.memberAgents" must be a unique list of up to 64 agent slugs');
      ok = false;
    } else if (typeof leadAgent === "string" && memberAgents.includes(leadAgent)) {
      record(teamId, '"teamInfo.memberAgents" must not include the lead agent');
      ok = false;
    } else {
      teamInfo = { leadAgent, memberAgents: [...memberAgents] };
    }
  }

  let members = null;
  if (!Array.isArray(raw.members) || raw.members.length < MIN_MEMBERS || raw.members.length > MAX_MEMBERS) {
    record(teamId, `"members" must list ${MIN_MEMBERS} to ${MAX_MEMBERS} members (one lead plus 2-7 members)`);
    ok = false;
  } else {
    const parsed = [];
    for (const [index, item] of raw.members.entries()) {
      const field = `members[${index}]`;
      if (!isRecord(item)) {
        record(teamId, `"${field}" must be an object`);
        ok = false;
        continue;
      }
      if (typeof item.id !== "string" || !SLUG_RE.test(item.id)) {
        record(teamId, `"${field}.id" must be an agent slug`);
        ok = false;
        continue;
      }
      if (item.role !== "lead" && item.role !== "member") {
        record(teamId, `"${field}.role" must be "lead" or "member"`);
        ok = false;
        continue;
      }
      const name = checkLocalized(teamId, `${field}.name`, item.name, 64);
      const profession = checkLocalized(teamId, `${field}.profession`, item.profession, 64);
      const memberAvatar = checkAvatar(teamId, `${field}.avatar`, item.avatar);
      if (!name || !profession || memberAvatar === null) {
        ok = false;
        continue;
      }
      parsed.push({ id: item.id, role: item.role, ...(memberAvatar ? { avatar: memberAvatar } : {}) });
    }
    if (parsed.length === raw.members.length) {
      const ids = parsed.map((member) => member.id);
      if (new Set(ids).size !== ids.length) {
        record(teamId, '"members[].id" must be unique');
        ok = false;
      }
      const leads = parsed.filter((member) => member.role === "lead");
      if (leads.length !== 1) {
        record(teamId, '"members" must contain exactly one role: "lead" member');
        ok = false;
      } else if (teamInfo && leads[0].id !== teamInfo.leadAgent) {
        record(teamId, 'the lead member id must equal "teamInfo.leadAgent"');
        ok = false;
      }
      members = parsed;
    }
  }

  if (teamInfo && members) {
    const memberIds = new Set(members.filter((member) => member.role === "member").map((member) => member.id));
    if (
      memberIds.size !== teamInfo.memberAgents.length ||
      teamInfo.memberAgents.some((id) => !memberIds.has(id))
    ) {
      record(teamId, '"teamInfo.memberAgents" must equal the non-lead "members[].id" set');
      ok = false;
    }
  }

  // 作者引用技能的字段只存在于源清单，打包时剥离（AGH 的 plugin.json.skills 是组件路径）
  let skillRefs = [];
  if (raw.skills !== undefined) {
    if (
      !Array.isArray(raw.skills) ||
      raw.skills.some((item) => typeof item !== "string" || !item.trim()) ||
      new Set(raw.skills).size !== raw.skills.length
    ) {
      record(teamId, '"skills" must be a unique list of repo-root skill directory names');
      ok = false;
    } else {
      skillRefs = raw.skills;
    }
  }

  if (!ok || !members || !teamInfo) return null;
  return { raw, name: raw.name, version: raw.version, agentName: raw.agentName, agents, teamInfo, members, skillRefs };
}

// ------------------------------ 文件读取 ------------------------------

function readContainedFile(teamId, root, relPath, maxBytes, label) {
  const normalized = relPath.startsWith("./") ? relPath.slice(2) : relPath;
  const parts = normalized.split("/");
  if (parts.some((part) => !part || part === "." || part === "..")) {
    record(teamId, `${label}: invalid path ${relPath}`);
    return null;
  }
  let current = root;
  for (let index = 0; index < parts.length - 1; index++) {
    current = path.join(current, parts[index]);
    const stat = fs.lstatSync(current, { throwIfNoEntry: false });
    if (!stat || stat.isSymbolicLink() || !stat.isDirectory()) {
      record(teamId, `${label}: missing directory ${relPath}`);
      return null;
    }
  }
  const file = path.join(current, parts[parts.length - 1]);
  const stat = fs.lstatSync(file, { throwIfNoEntry: false });
  if (!stat || stat.isSymbolicLink() || !stat.isFile()) {
    record(teamId, `${label}: missing regular file ${relPath}`);
    return null;
  }
  if (stat.size > maxBytes) {
    record(teamId, `${label}: ${humanSize(stat.size)} exceeds ${humanSize(maxBytes)}`);
    return null;
  }
  return fs.readFileSync(file);
}

function agentSource(bytes, teamId, label) {
  const source = bytes.toString("utf8").replace(/^\uFEFF/, "");
  if (source.includes("\0")) {
    record(teamId, `${label}: contains a NUL byte`);
    return null;
  }
  return source;
}

function splitFrontmatter(source, teamId, label) {
  if (!source.startsWith("---")) return { body: source };
  const match = /^---\r?\n([\s\S]{0,16384}?)\r?\n---[ \t]*(?:\r?\n|$)/.exec(source);
  if (!match) {
    record(teamId, `${label}: frontmatter block is not closed`);
    return null;
  }
  return { frontmatter: match[1], body: source.slice(match[0].length) };
}

function checkAgentFrontmatter(teamId, label, frontmatter) {
  for (const line of frontmatter.split(/\r?\n/)) {
    const match = /^(?:"([^"]+)"|'([^']+)'|([A-Za-z0-9_-]+))[ \t]*:/.exec(line);
    const key = match?.[1] ?? match?.[2] ?? match?.[3];
    if (key === undefined) continue;
    if (EXECUTION_FRONTMATTER_KEYS.has(key)) {
      record(teamId, `${label}: frontmatter field "${key}" is not allowed`);
      return false;
    }
    if (TEAM_FRONTMATTER_KEYS.has(key)) {
      record(teamId, `${label}: team frontmatter field "${key}" is not allowed; describe skills in the persona body`);
      return false;
    }
  }
  return true;
}

function validateTeamSettings(teamId, value, members) {
  if (!isRecord(value)) {
    record(teamId, "settings.json must be a JSON object");
    return null;
  }
  if (value.mode === "multi-agent") return validateMultiAgentSettings(teamId, value, members);
  return validateMultiPerspectiveSettings(teamId, value);
}

function validateMultiPerspectiveSettings(teamId, value) {
  let ok = true;
  const allowed = new Set([...Object.keys(TEAM_SETTINGS_REQUIRED), "allowNestedSubagents", ...Object.keys(TEAM_SETTINGS_RANGES)]);
  for (const key of Object.keys(value)) {
    if (!allowed.has(key)) {
      record(teamId, `settings.json has unknown field "${key}"`);
      ok = false;
    }
  }
  for (const [key, expected] of Object.entries(TEAM_SETTINGS_REQUIRED)) {
    if (value[key] !== expected) {
      if (key === "mode") {
        record(teamId, 'settings.json "mode" must be "multi-perspective" or "multi-agent"');
      } else {
        record(teamId, `settings.json "${key}" must be ${JSON.stringify(expected)}`);
      }
      ok = false;
    }
  }
  if (value.allowNestedSubagents !== undefined && value.allowNestedSubagents !== false) {
    record(teamId, 'settings.json "allowNestedSubagents" must be false when present');
    ok = false;
  }
  for (const [key, range] of Object.entries(TEAM_SETTINGS_RANGES)) {
    if (value[key] === undefined) continue;
    if (
      !Number.isInteger(value[key]) ||
      value[key] < range.min ||
      (range.max !== undefined && value[key] > range.max)
    ) {
      record(teamId, `settings.json "${key}" must be an integer in ${range.min}..${range.max}`);
      ok = false;
    }
  }
  return ok ? value : null;
}

function checkSettingsInteger(teamId, value, key, min, max) {
  if (!Number.isInteger(value[key]) || value[key] < min || value[key] > max) {
    record(teamId, `settings.json "${key}" must be an integer in ${min}..${max}`);
    return false;
  }
  return true;
}

function checkMemberPolicySkills(teamId, field, skills) {
  if (!Array.isArray(skills)) {
    record(teamId, `${field}.skills must be a list of package-local skill short names`);
    return false;
  }
  let ok = true;
  if (skills.length > MEMBER_POLICY_SKILLS_MAX) {
    record(teamId, `${field}.skills must list at most ${MEMBER_POLICY_SKILLS_MAX} skills`);
    ok = false;
  }
  const seen = new Set();
  for (const [index, skill] of skills.entries()) {
    if (
      typeof skill !== "string" ||
      skill.length > MEMBER_POLICY_SKILL_MAX_LENGTH ||
      !MEMBER_POLICY_SKILL_RE.test(skill)
    ) {
      record(teamId, `${field}.skills[${index}] must be a package-local skill short name without whitespace, ":" or path separators`);
      ok = false;
      continue;
    }
    if (seen.has(skill)) {
      record(teamId, `${field}.skills must not repeat "${skill}"`);
      ok = false;
    }
    seen.add(skill);
  }
  return ok;
}

function checkMemberPolicyTools(teamId, field, tools, skills) {
  if (!Array.isArray(tools)) {
    record(teamId, `${field}.tools must be a list containing only "skill_read"`);
    return false;
  }
  let ok = true;
  if (tools.length > 1) {
    record(teamId, `${field}.tools must list at most one tool`);
    ok = false;
  }
  for (const [index, tool] of tools.entries()) {
    if (tool !== "skill_read") {
      record(teamId, `${field}.tools[${index}] must be "skill_read"`);
      ok = false;
    }
  }
  if (Array.isArray(skills) && skills.length > 0 && !tools.includes("skill_read")) {
    record(teamId, `${field}.tools must include "skill_read" when "skills" is not empty`);
    ok = false;
  }
  return ok;
}

function validateMemberPolicies(teamId, policies, members) {
  if (
    !Array.isArray(policies) ||
    policies.length < MULTI_AGENT_MEMBER_POLICIES_MIN ||
    policies.length > MULTI_AGENT_MEMBER_POLICIES_MAX
  ) {
    record(
      teamId,
      `settings.json "memberPolicies" must be a list of ${MULTI_AGENT_MEMBER_POLICIES_MIN} to ${MULTI_AGENT_MEMBER_POLICIES_MAX} member policies`
    );
    return false;
  }
  let ok = true;
  const expectedMemberIds = new Set(
    members.filter((member) => member.role === "member").map((member) => member.id)
  );
  const seenMemberIds = new Set();
  for (const [index, policy] of policies.entries()) {
    const field = `settings.json "memberPolicies[${index}]"`;
    if (!isRecord(policy)) {
      record(teamId, `${field} must be an object`);
      ok = false;
      continue;
    }
    for (const key of Object.keys(policy)) {
      if (!MEMBER_POLICY_KEYS.has(key)) {
        record(teamId, `${field} has unknown field "${key}"`);
        ok = false;
      }
    }
    if (typeof policy.memberId !== "string" || !SLUG_RE.test(policy.memberId)) {
      record(teamId, `${field}.memberId must be an agent slug`);
      ok = false;
    } else if (!expectedMemberIds.has(policy.memberId)) {
      record(teamId, `${field}.memberId must name a non-lead member of the team`);
      ok = false;
    } else if (seenMemberIds.has(policy.memberId)) {
      record(teamId, `settings.json "memberPolicies" must not repeat memberId "${policy.memberId}"`);
      ok = false;
    } else {
      seenMemberIds.add(policy.memberId);
    }
    if (!checkMemberPolicySkills(teamId, field, policy.skills)) ok = false;
    if (!checkMemberPolicyTools(teamId, field, policy.tools, policy.skills)) ok = false;
  }
  if (
    expectedMemberIds.size !== seenMemberIds.size ||
    [...expectedMemberIds].some((id) => !seenMemberIds.has(id))
  ) {
    record(teamId, 'settings.json "memberPolicies" must cover every non-lead member exactly once');
    ok = false;
  }
  return ok;
}

function validateMultiAgentSettings(teamId, value, members) {
  let ok = true;
  for (const key of Object.keys(value)) {
    if (!MULTI_AGENT_SETTINGS_KEYS.has(key)) {
      record(teamId, `settings.json has unknown field "${key}"`);
      ok = false;
    }
  }
  for (const [key, expected] of Object.entries(MULTI_AGENT_SETTINGS_REQUIRED)) {
    if (value[key] !== expected) {
      record(teamId, `settings.json "${key}" must be ${JSON.stringify(expected)}`);
      ok = false;
    }
  }
  if (typeof value.allowParallel !== "boolean") {
    record(teamId, 'settings.json "allowParallel" must be a boolean');
    ok = false;
  }
  const concurrencyOk = checkSettingsInteger(teamId, value, "maxConcurrency", 1, 4);
  if (!concurrencyOk) ok = false;
  const subagentsOk = checkSettingsInteger(teamId, value, "maxSubagents", 1, 7);
  if (!subagentsOk) ok = false;
  if (value.timeoutMs !== undefined && !checkSettingsInteger(teamId, value, "timeoutMs", 1000, 300000)) {
    ok = false;
  }
  if (value.maxRetries !== undefined && value.maxRetries !== 0) {
    record(teamId, 'settings.json "maxRetries" must be 0');
    ok = false;
  }
  if (value.allowParallel === false && concurrencyOk && value.maxConcurrency !== 1) {
    record(teamId, 'settings.json "maxConcurrency" must be 1 when "allowParallel" is false');
    ok = false;
  }
  if (concurrencyOk && subagentsOk && value.maxConcurrency > value.maxSubagents) {
    record(teamId, 'settings.json "maxConcurrency" must not exceed "maxSubagents"');
    ok = false;
  }
  if (!validateMemberPolicies(teamId, value.memberPolicies, members)) ok = false;
  return ok ? value : null;
}

// memberPolicies 的 skills 必须指向该团实际打进包的技能（plugin.json 引用 + 内嵌 skills/ 并集）。
function validateMemberPolicySkillReferences(teamId, settings, resolvedSkills) {
  if (settings.mode !== "multi-agent") return true;
  const available = new Set(resolvedSkills.map((skill) => skill.name));
  let ok = true;
  for (const [index, policy] of settings.memberPolicies.entries()) {
    for (const [skillIndex, skill] of policy.skills.entries()) {
      if (!available.has(skill)) {
        record(
          teamId,
          `settings.json "memberPolicies[${index}].skills[${skillIndex}]": "${skill}" is not among this team's packaged skills`
        );
        ok = false;
      }
    }
  }
  return ok;
}

function validateTeamMcp(teamId, value) {
  if (!isRecord(value) || Object.keys(value).length !== 1 || !isRecord(value.mcpServers)) {
    record(teamId, '.mcp.json must be an object with only "mcpServers"');
    return false;
  }
  const servers = value.mcpServers;
  if (Object.keys(servers).length > MAX_MCP_SERVERS) {
    record(teamId, `.mcp.json has more than ${MAX_MCP_SERVERS} servers`);
    return false;
  }
  for (const [id, config] of Object.entries(servers)) {
    if (!MCP_ID_RE.test(id) || !isRecord(config) || Object.keys(config).some((key) => !["type", "url", "available_tools"].includes(key))) {
      record(teamId, `.mcp.json server "${id}" has an invalid shape`);
      return false;
    }
    let url;
    try {
      url = new URL(config.url);
    } catch {
      record(teamId, `.mcp.json server "${id}" has an invalid url`);
      return false;
    }
    if (
      url.protocol !== "https:" ||
      url.pathname !== "/mcp" ||
      url.username ||
      url.password ||
      url.search ||
      url.hash ||
      (config.type !== undefined && !["http", "streamable-http", "streamable_http"].includes(config.type)) ||
      (config.available_tools !== undefined &&
        (!Array.isArray(config.available_tools) ||
          config.available_tools.length > 128 ||
          config.available_tools.some((tool) => typeof tool !== "string" || !MCP_ID_RE.test(tool))))
    ) {
      record(teamId, `.mcp.json server "${id}" violates the team MCP gate`);
      return false;
    }
  }
  return true;
}

// ------------------------------ 技能 ------------------------------

function collectDirectoryFiles(teamId, skillName, dir, prefix) {
  const entries = [];

  const walk = (absDir, relDir) => {
    const children = fs.readdirSync(absDir, { withFileTypes: true }).sort((a, b) => compareNames(a.name, b.name));
    for (const child of children) {
      if (SKIPPED_NAMES.has(child.name)) continue;
      const abs = path.join(absDir, child.name);
      const rel = relDir ? `${relDir}/${child.name}` : child.name;
      if (child.isSymbolicLink()) {
        record(teamId, `skill "${skillName}": symlink not allowed: ${prefix}/${rel}`);
        continue;
      }
      if (child.isDirectory()) {
        walk(abs, rel);
        continue;
      }
      if (!child.isFile()) {
        record(teamId, `skill "${skillName}": unsupported file type: ${prefix}/${rel}`);
        continue;
      }
      const stat = fs.statSync(abs);
      entries.push({ name: `${prefix}/${rel}`, absPath: abs, size: stat.size });
    }
  };

  walk(dir, "");
  return entries;
}

function resolveEmbeddedSkills(teamId, teamDir) {
  const embeddedDir = path.join(teamDir, "skills");
  const stat = fs.lstatSync(embeddedDir, { throwIfNoEntry: false });
  if (!stat) return [];
  if (stat.isSymbolicLink() || !stat.isDirectory()) {
    record(teamId, "skills/ in the team directory must be a real directory");
    return null;
  }
  const skills = [];
  for (const entry of fs.readdirSync(embeddedDir, { withFileTypes: true }).sort((a, b) => compareNames(a.name, b.name))) {
    if (SKIPPED_NAMES.has(entry.name)) continue;
    if (!entry.isDirectory() || entry.isSymbolicLink()) {
      record(teamId, `embedded skills/${entry.name} must be a skill directory`);
      continue;
    }
    if (!fs.existsSync(path.join(embeddedDir, entry.name, "SKILL.md"))) {
      record(teamId, `embedded skills/${entry.name} is missing SKILL.md`);
      continue;
    }
    skills.push({ name: entry.name, dir: path.join(embeddedDir, entry.name) });
  }
  return skills;
}

function resolveReferencedSkill(teamId, name) {
  if (/[/\\]/.test(name) || name === "." || name === "..") {
    record(teamId, `skill "${name}" must be a directory name at the repo root, not a path`);
    return null;
  }
  const dir = path.join(REPO_ROOT, name);
  const stat = fs.lstatSync(dir, { throwIfNoEntry: false });
  if (!stat) {
    record(teamId, `skill "${name}": directory not found at repo root`);
    return null;
  }
  if (stat.isSymbolicLink() || !stat.isDirectory()) {
    record(teamId, `skill "${name}": must be a real directory at repo root`);
    return null;
  }
  if (!fs.existsSync(path.join(dir, "SKILL.md"))) {
    record(teamId, `skill "${name}": missing SKILL.md`);
    return null;
  }
  return { name, dir };
}

function resolveSkills(teamId, teamDir, refs) {
  const embedded = resolveEmbeddedSkills(teamId, teamDir);
  if (!embedded) return null;
  const skills = new Map();
  for (const skill of embedded) skills.set(skill.name, skill);
  for (const name of refs) {
    const skill = resolveReferencedSkill(teamId, name);
    if (!skill) continue;
    if (skills.has(skill.name)) {
      record(teamId, `skill "${skill.name}" is declared both in plugin.json.skills and embedded skills/`);
      continue;
    }
    skills.set(skill.name, skill);
  }
  return [...skills.values()];
}

// ------------------------------ 团队文件 ------------------------------

function collectTeamFiles(teamId, teamDir) {
  const files = [];
  const walk = (absDir, relDir) => {
    const children = fs.readdirSync(absDir, { withFileTypes: true }).sort((a, b) => compareNames(a.name, b.name));
    for (const child of children) {
      if (SKIPPED_NAMES.has(child.name)) continue;
      const rel = relDir ? `${relDir}/${child.name}` : child.name;
      if (rel === "plugin.json" || rel === "skills" || rel === "avatars") continue;
      const abs = path.join(absDir, child.name);
      if (child.isSymbolicLink()) {
        record(teamId, `symlink not allowed in team directory: ${rel}`);
        continue;
      }
      if (child.isDirectory()) {
        walk(abs, rel);
        continue;
      }
      if (!child.isFile()) {
        record(teamId, `unsupported file type: ${rel}`);
        continue;
      }
      const stat = fs.statSync(abs);
      files.push({ name: rel, absPath: abs, size: stat.size });
    }
  };
  walk(teamDir, "");
  return files;
}

function validateTeamContent(teamId, teamDir, plugin, rawPluginBytes) {
  // agents/ 只能包含声明的文件
  const expectedPaths = new Map();
  const mainPath =
    plugin.agents.find((candidate) => candidate === `./agents/${plugin.agentName}.md`) ??
    plugin.agents.find((candidate) => candidate.endsWith(`/${plugin.agentName}.md`)) ??
    (plugin.agents.includes("./agents/team-lead.md") ? "./agents/team-lead.md" : undefined);
  if (!mainPath) {
    record(teamId, `lead agent file ./agents/${plugin.agentName}.md is not listed in "agents"`);
    return null;
  }
  for (const member of plugin.members) {
    expectedPaths.set(member.id, member.role === "lead" ? mainPath : `./agents/${member.id}.md`);
  }
  const expectedSet = new Set(expectedPaths.values());
  if (expectedSet.size !== expectedPaths.size || expectedSet.size !== plugin.agents.length) {
    record(teamId, "each member must map to a distinct agent file and every declared agent must be used");
    return null;
  }
  if (plugin.agents.some((candidate) => !expectedSet.has(candidate))) {
    record(teamId, "agents lists a file that is not mapped to any member");
    return null;
  }

  const agentsDir = path.join(teamDir, "agents");
  const agentsStat = fs.lstatSync(agentsDir, { throwIfNoEntry: false });
  if (!agentsStat || agentsStat.isSymbolicLink() || !agentsStat.isDirectory()) {
    record(teamId, "team directory must contain a real agents/ directory");
    return null;
  }
  const presentAgentFiles = new Map();
  const walkAgents = (absDir, relDir) => {
    for (const entry of fs.readdirSync(absDir, { withFileTypes: true }).sort((a, b) => compareNames(a.name, b.name))) {
      if (SKIPPED_NAMES.has(entry.name)) continue;
      const rel = relDir ? `${relDir}/${entry.name}` : entry.name;
      const abs = path.join(absDir, entry.name);
      if (entry.isSymbolicLink()) {
        record(teamId, `agents/${rel}: symlink not allowed`);
        continue;
      }
      if (entry.isDirectory()) {
        walkAgents(abs, rel);
        continue;
      }
      if (!entry.isFile()) {
        record(teamId, `agents/${rel}: unsupported file type`);
        continue;
      }
      presentAgentFiles.set(`./agents/${rel}`, abs);
    }
  };
  walkAgents(agentsDir, "");
  for (const pathName of presentAgentFiles.keys()) {
    if (!expectedSet.has(pathName)) {
      record(teamId, `agents/ contains an undeclared file: ${pathName}`);
    }
  }
  for (const pathName of expectedSet) {
    if (!presentAgentFiles.has(pathName)) {
      record(teamId, `declared agent file is missing: ${pathName}`);
    }
  }

  let totalContentBytes = 0;
  for (const [memberId, pathName] of expectedPaths) {
    const bytes = readContainedFile(teamId, teamDir, pathName, MAX_AGENT_FILE_BYTES, `agent ${memberId}`);
    if (!bytes) return null;
    const source = agentSource(bytes, teamId, pathName);
    if (source === null) return null;
    const split = splitFrontmatter(source, teamId, pathName);
    if (!split) return null;
    if (split.frontmatter !== undefined && !checkAgentFrontmatter(teamId, pathName, split.frontmatter)) return null;
    const persona = split.body.trim();
    if (!persona || persona.length > SYSTEM_PROMPT_APPEND_MAX) {
      record(teamId, `${pathName}: persona body must be 1 to ${SYSTEM_PROMPT_APPEND_MAX} characters`);
      return null;
    }
    totalContentBytes += Buffer.byteLength(persona);
  }

  const workflowBytes = readContainedFile(teamId, teamDir, "./workflow.md", MAX_AGENT_FILE_BYTES, "workflow");
  if (!workflowBytes) return null;
  const workflowSource = agentSource(workflowBytes, teamId, "workflow.md");
  if (workflowSource === null) return null;
  const workflow = workflowSource.trim();
  if (!workflow || workflow.length > SYSTEM_PROMPT_APPEND_MAX) {
    record(teamId, `workflow.md must be 1 to ${SYSTEM_PROMPT_APPEND_MAX} characters`);
    return null;
  }
  totalContentBytes += Buffer.byteLength(workflow);

  const settingsBytes = readContainedFile(teamId, teamDir, "./settings.json", MAX_SETTINGS_FILE_BYTES, "settings.json");
  if (!settingsBytes) return null;
  const settingsSource = agentSource(settingsBytes, teamId, "settings.json");
  if (settingsSource === null) return null;
  let settings;
  try {
    settings = JSON.parse(settingsSource);
  } catch (error) {
    record(teamId, `settings.json is not valid JSON (${error?.message ?? String(error)})`);
    return null;
  }
  if (!validateTeamSettings(teamId, settings, plugin.members)) return null;

  const mcpStat = fs.lstatSync(path.join(teamDir, ".mcp.json"), { throwIfNoEntry: false });
  if (mcpStat) {
    const mcpBytes = readContainedFile(teamId, teamDir, "./.mcp.json", MAX_MCP_FILE_BYTES, ".mcp.json");
    if (!mcpBytes) return null;
    const mcpSource = agentSource(mcpBytes, teamId, ".mcp.json");
    if (mcpSource === null) return null;
    let mcp;
    try {
      mcp = JSON.parse(mcpSource);
    } catch (error) {
      record(teamId, `.mcp.json is not valid JSON (${error?.message ?? String(error)})`);
      return null;
    }
    if (!validateTeamMcp(teamId, mcp)) return null;
  }

  if (totalContentBytes > MAX_TEAM_CONTENT_BYTES) {
    record(teamId, `workflow plus personas is ${humanSize(totalContentBytes)}, limit is ${humanSize(MAX_TEAM_CONTENT_BYTES)}`);
    return null;
  }

  const skills = resolveSkills(teamId, teamDir, plugin.skillRefs);
  if (!skills) return null;
  if (!validateMemberPolicySkillReferences(teamId, settings, skills)) return null;

  // 源插件清单只剥离作者用的 skills 引用字段，其余字节保持不变
  let pluginBytes;
  if (plugin.raw.skills !== undefined) {
    const packaged = { ...plugin.raw };
    delete packaged.skills;
    pluginBytes = Buffer.from(`${JSON.stringify(packaged, null, 2)}\n`, "utf8");
  } else {
    pluginBytes = rawPluginBytes;
  }

  const teamFiles = collectTeamFiles(teamId, teamDir);
  const skillFiles = skills.flatMap((skill) => collectDirectoryFiles(teamId, skill.name, skill.dir, `skills/${skill.name}`));

  return {
    plugin,
    settings,
    skills,
    files: [
      { name: "plugin.json", data: pluginBytes, size: pluginBytes.length },
      ...teamFiles.map((file) => ({ name: file.name, data: fs.readFileSync(file.absPath), size: file.size })),
      ...skillFiles.map((file) => ({ name: file.name, data: fs.readFileSync(file.absPath), size: file.size })),
    ],
  };
}

// ------------------------------ ZIP ------------------------------

const CRC_TABLE = (() => {
  const table = new Uint32Array(256);
  for (let i = 0; i < 256; i++) {
    let c = i;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    table[i] = c >>> 0;
  }
  return table;
})();

function crc32(buf) {
  let c = 0xffffffff;
  for (let i = 0; i < buf.length; i++) c = CRC_TABLE[(c ^ buf[i]) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}

// 手写 ZIP：仓库没有依赖清单，不想为打包引入 npm 包。
// 只实现 store 与 deflate 两种方式，条目数、大小都远低于 zip64 门槛。
function buildZip(files) {
  const localChunks = [];
  const centralChunks = [];
  let offset = 0;

  for (const file of files) {
    const nameBuf = Buffer.from(file.name, "utf8");
    const deflated = zlib.deflateRawSync(file.data, { level: 9 });
    const useDeflate = deflated.length < file.data.length;
    const payload = useDeflate ? deflated : file.data;
    const method = useDeflate ? 8 : 0;
    const checksum = crc32(file.data);

    const local = Buffer.alloc(30);
    local.writeUInt32LE(0x04034b50, 0);
    local.writeUInt16LE(20, 4);
    local.writeUInt16LE(0x0800, 6); // 文件名按 UTF-8
    local.writeUInt16LE(method, 8);
    local.writeUInt16LE(FIXED_DOS_TIME, 10);
    local.writeUInt16LE(FIXED_DOS_DATE, 12);
    local.writeUInt32LE(checksum, 14);
    local.writeUInt32LE(payload.length, 18);
    local.writeUInt32LE(file.data.length, 22);
    local.writeUInt16LE(nameBuf.length, 26);
    local.writeUInt16LE(0, 28);

    const central = Buffer.alloc(46);
    central.writeUInt32LE(0x02014b50, 0);
    central.writeUInt16LE(0x031e, 4); // made by unix, 3.0
    central.writeUInt16LE(20, 6);
    central.writeUInt16LE(0x0800, 8);
    central.writeUInt16LE(method, 10);
    central.writeUInt16LE(FIXED_DOS_TIME, 12);
    central.writeUInt16LE(FIXED_DOS_DATE, 14);
    central.writeUInt32LE(checksum, 16);
    central.writeUInt32LE(payload.length, 20);
    central.writeUInt32LE(file.data.length, 24);
    central.writeUInt16LE(nameBuf.length, 28);
    central.writeUInt16LE(0, 30);
    central.writeUInt16LE(0, 32);
    central.writeUInt16LE(0, 34);
    central.writeUInt16LE(0, 36);
    central.writeUInt32LE((FIXED_FILE_MODE << 16) >>> 0, 38);
    central.writeUInt32LE(offset, 42);

    localChunks.push(local, nameBuf, payload);
    centralChunks.push(central, nameBuf);
    offset += local.length + nameBuf.length + payload.length;
  }

  const centralBuf = Buffer.concat(centralChunks);
  const eocd = Buffer.alloc(22);
  eocd.writeUInt32LE(0x06054b50, 0);
  eocd.writeUInt16LE(0, 4);
  eocd.writeUInt16LE(0, 6);
  eocd.writeUInt16LE(files.length, 8);
  eocd.writeUInt16LE(files.length, 10);
  eocd.writeUInt32LE(centralBuf.length, 12);
  eocd.writeUInt32LE(offset, 16);
  eocd.writeUInt16LE(0, 20);

  return Buffer.concat([...localChunks, centralBuf, eocd]);
}

function selfCheck(teamId, files) {
  let ok = true;
  if (files.length > MAX_ENTRIES) {
    record(teamId, `package has ${files.length} entries, limit is ${MAX_ENTRIES}`);
    ok = false;
  }
  const seen = new Set();
  for (const file of files) {
    const parts = file.name.split("/");
    if (
      !file.name ||
      file.name.startsWith("/") ||
      /[\\:\u0000-\u001f]/.test(file.name) ||
      parts.some((part) => !part || part === "." || part === ".." || /[. ]$/.test(part))
    ) {
      record(teamId, `unsafe entry path: ${JSON.stringify(file.name)}`);
      ok = false;
    }
    if (seen.has(file.name)) {
      record(teamId, `duplicate entry path: ${file.name}`);
      ok = false;
    }
    seen.add(file.name);
    if (parts.length > MAX_PATH_DEPTH) {
      record(teamId, `path deeper than ${MAX_PATH_DEPTH} segments: ${file.name}`);
      ok = false;
    }
    if (file.size > MAX_FILE_BYTES) {
      record(teamId, `file larger than ${humanSize(MAX_FILE_BYTES)}: ${file.name} (${humanSize(file.size)})`);
      ok = false;
    }
  }
  const expanded = files.reduce((sum, file) => sum + file.size, 0);
  if (expanded > MAX_EXPANDED_BYTES) {
    record(teamId, `expanded size ${humanSize(expanded)} exceeds ${humanSize(MAX_EXPANDED_BYTES)}`);
    ok = false;
  }
  for (const required of ["plugin.json", "workflow.md", "settings.json"]) {
    if (!files.some((file) => file.name === required)) {
      record(teamId, `package root has no ${required}`);
      ok = false;
    }
  }
  return ok;
}

function packTeam(team, files) {
  const sorted = [...files].sort((a, b) => compareNames(a.name, b.name));
  const expanded = sorted.reduce((sum, file) => sum + file.size, 0);
  const largest = sorted.reduce((max, file) => (file.size > max.size ? file : max), sorted[0]);
  const archive = buildZip(sorted);
  if (archive.length > MAX_ARCHIVE_BYTES) {
    record(
      team.plugin.name,
      `archive ${humanSize(archive.length)} exceeds ${humanSize(MAX_ARCHIVE_BYTES)} (expanded ${humanSize(expanded)})`
    );
    return null;
  }
  return {
    team,
    files: sorted,
    archive,
    entries: sorted.length,
    expanded,
    largest,
    size: archive.length,
    sha256: crypto.createHash("sha256").update(archive).digest("hex"),
  };
}

function writePackage(result) {
  fs.mkdirSync(DIST_DIR, { recursive: true });
  const target = path.join(DIST_DIR, `${result.team.plugin.name}-${result.team.plugin.version}.zip`);
  fs.writeFileSync(target, result.archive);
  return target;
}

// ------------------------------ 构建 ------------------------------

function listTeamDeclarations() {
  const entries = fs.readdirSync(EXPERTS_DIR, { withFileTypes: true });
  const declarations = [];
  for (const entry of entries.sort((a, b) => compareNames(a.name, b.name))) {
    if (!entry.isDirectory() || entry.name.startsWith(".")) continue;
    const dir = path.join(EXPERTS_DIR, entry.name);
    const pluginFile = path.join(dir, "plugin.json");
    if (!fs.existsSync(pluginFile)) {
      record(entry.name, `missing plugin.json under experts/${entry.name}/`);
      continue;
    }
    declarations.push({ dirName: entry.name, dir, pluginFile });
  }
  return declarations;
}

function buildTeam(declaration) {
  const dirStat = fs.lstatSync(declaration.dir);
  if (dirStat.isSymbolicLink()) {
    record(declaration.dirName, "team directory must not be a symlink");
    return null;
  }
  let rawPluginBytes;
  let rawPlugin;
  try {
    rawPluginBytes = fs.readFileSync(declaration.pluginFile);
    rawPlugin = JSON.parse(rawPluginBytes.toString("utf8"));
  } catch (error) {
    record(declaration.dirName, `plugin.json is not valid JSON (${error?.message ?? String(error)})`);
    return null;
  }
  if (isRecord(rawPlugin) && rawPlugin.expertType === "agent") return null;
  const plugin = checkPlugin(declaration.dirName, declaration.dirName, rawPlugin);
  if (!plugin) return null;
  return validateTeamContent(declaration.dirName, declaration.dir, plugin, rawPluginBytes);
}

function main() {
  if (!fs.existsSync(EXPERTS_DIR)) {
    console.error(`Expert team build FAILED:\n  ❌ experts/ not found at ${EXPERTS_DIR}`);
    process.exit(2);
  }

  let declarations;
  try {
    declarations = listTeamDeclarations();
  } catch (error) {
    console.error(`❌ Could not read experts/: ${error?.message ?? String(error)}`);
    process.exit(1);
  }
  if (declarations.length === 0) {
    record("experts", "no expert team directories found under experts/ (expected experts/<team-id>/plugin.json)");
  }

  const packed = [];
  // 先全部校验与打包，确认没有问题再落盘：任一失败时不留下半成品
  for (const declaration of declarations) {
    try {
      const content = buildTeam(declaration);
      if (!content) continue;
      if (!selfCheck(declaration.dirName, content.files)) continue;
      const result = packTeam({ plugin: content.plugin, settings: content.settings, skills: content.skills }, content.files);
      if (result) packed.push(result);
    } catch (error) {
      console.error(`❌ [${declaration.dirName}] unexpected build error: ${error?.stack ?? error}`);
      process.exit(1);
    }
  }

  if (problems.length > 0) {
    console.error("\nExpert team build FAILED:");
    for (const problem of problems) console.error(`  ❌ ${problem}`);
    process.exit(2);
  }

  const built = packed.map((result) => ({ ...result, target: writePackage(result) }));

  for (const result of built) {
    console.log(`\n✅ ${result.team.plugin.name} ${result.team.plugin.version}`);
    console.log(`   package:  ${path.relative(REPO_ROOT, result.target)}`);
    console.log(
      `   entries:  ${result.entries} (skills ${result.team.skills.length}, members ${result.team.plugin.members.length})`
    );
    console.log(`   max file: ${humanSize(result.largest.size)}  ${result.largest.name}`);
    console.log(`   expanded: ${humanSize(result.expanded)} / ${humanSize(MAX_EXPANDED_BYTES)}`);
    console.log(`   archive:  ${humanSize(result.size)} / ${humanSize(MAX_ARCHIVE_BYTES)}`);
    console.log("   symlinks: none");
    console.log(`   size:     ${result.size}`);
    console.log(`   sha256:   ${result.sha256}`);
  }

  console.log(`\nBuilt ${built.length} expert team package(s).`);
  process.exit(0);
}

main();

/**
 * 旧客户端（v2.0.2-v2.0.4）的 SKILL_BUNDLE_FRONTMATTER_KEYS 白名单不含这 4 个
 * 阿语顶层字段，安装/更新会直接失败。打包 zip 时只改写包内副本的 SKILL.md，
 * 源文件与清单生成仍保留这些字段给新客户端展示。
 */
export const STRIPPED_FRONTMATTER_KEYS = new Set([
  "name_ar",
  "description_ar",
  "examples_ar",
  "category_name_ar",
]);

const FRONTMATTER_RE = /^(\uFEFF?---\r?\n)([\s\S]*?)^(---[ \t]*(?:\r?\n|$))/m;
const TOP_LEVEL_KEY_RE = /^["']?([A-Za-z0-9_-]+)["']?[ \t]*:/;

/**
 * 返回移除指定顶层 frontmatter 键后的内容；没有可移除的键时原样返回入参。
 * 入参为 Buffer 时返回 Buffer，为 string 时返回 string。
 */
export function stripSkillFrontmatterFields(source) {
  const text = typeof source === "string" ? source : source.toString("utf8");
  const match = FRONTMATTER_RE.exec(text);
  if (!match) return source;

  const lines = match[2].match(/[^\n]*\n|[^\n]+$/g) ?? [];
  const kept = [];
  let skipping = false;

  for (const line of lines) {
    const content = line.replace(/\r?\n$/, "");
    if (skipping) {
      // YAML 顶层键的续行：缩进行、空行，或从第 0 列开始的序列项
      if (content === "" || /^[ \t]/.test(content) || /^-(?:[ \t]|$)/.test(content)) continue;
      skipping = false;
    }
    const keyMatch = TOP_LEVEL_KEY_RE.exec(content);
    if (keyMatch && STRIPPED_FRONTMATTER_KEYS.has(keyMatch[1])) {
      skipping = true;
      continue;
    }
    kept.push(line);
  }

  if (kept.length === lines.length) return source;
  const stripped = match[1] + kept.join("") + match[3] + text.slice(match[0].length);
  return typeof source === "string" ? stripped : Buffer.from(stripped, "utf8");
}

#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';

function arg(name) {
  const i = process.argv.indexOf(name);
  return i >= 0 ? process.argv[i + 1] : undefined;
}

const file = arg('--state');
if (!file) {
  console.error('Usage: node scripts/validate-workflow-state.mjs --state <workflow-state.json>');
  process.exit(2);
}

const fullPath = path.resolve(file);
let state;
try {
  state = JSON.parse(fs.readFileSync(fullPath, 'utf8'));
} catch (err) {
  console.error(`FAIL Cannot read valid JSON: ${err.message}`);
  process.exit(1);
}

const errors = [];
const modes = new Set(['integrated', 'preview_then_plugin', 'html_only', 'prompt_only', 'direct_migration']);
const aghStatuses = new Set(['not_started', 'building', 'built', 'packed', 'installed', 'verified', 'blocked']);
if (!modes.has(state.mode)) errors.push(`Unknown mode: ${state.mode}`);
if (typeof state.plugin_authorized !== 'boolean') errors.push('plugin_authorized must be boolean');
if (!state.agh || !aghStatuses.has(state.agh.status)) errors.push(`agh.status must be one of: ${[...aghStatuses].join(', ')}`);

if (state.mode === 'preview_then_plugin' && state.phase === 'awaiting_html_review') {
  if (state.plugin_authorized !== false) errors.push('Preview gate violation: plugin_authorized must be false while awaiting HTML review');
  if (state.agh?.status !== 'not_started') errors.push('Preview gate violation: agh.status must be not_started while awaiting HTML review');
  if (state.next_allowed_action !== 'wait_for_user_review') errors.push('Preview gate violation: next_allowed_action must be wait_for_user_review');
}

if (state.mode === 'html_only' || state.mode === 'prompt_only') {
  if (state.plugin_authorized !== false) errors.push(`${state.mode} must not authorize AGH generation`);
  if (state.agh?.status !== 'not_started') errors.push(`${state.mode} must keep agh.status=not_started`);
}

if (state.mode === 'integrated' || state.mode === 'direct_migration') {
  if (state.plugin_authorized !== true) errors.push(`${state.mode} must authorize the requested AGH workflow`);
}

if (errors.length) {
  console.error('Workflow state validation failed:');
  for (const e of errors) console.error(`- ${e}`);
  process.exit(1);
}

console.log(`OK workflow state: ${state.mode} / ${state.phase}`);

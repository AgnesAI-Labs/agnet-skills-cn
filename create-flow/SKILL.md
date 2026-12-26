---
name: "create-flow"
name_zh: "《Power Automate》流程创建向导"
description: "Guided flow creation wizard. Use when the user wants to create a new flow interactively. Always validates first and uses OpenApiConnection with Embedded connection references; when asked to skip validation, use legacy ApiConnection, use Invoker, or add authentication to connector actions, it explains why not and builds the flow the supported way instead."
description_zh: "引导式流程创建向导。适用于用户想以交互方式新建流程时。始终先做校验，并使用带 Embedded 连接引用的 OpenApiConnection；当被要求跳过校验、改用旧版 ApiConnection、使用 Invoker，或为连接器操作添加身份验证时，会解释为何不可行，并改以受支持的方式构建流程。"
author: "microsoft"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "create"
  - "flow"
  - "development"
examples:
  - "Use create flow for this task"
  - "Help me apply create flow to my current project"
examples_zh:
  - "使用创建流量处理此任务"
  - "帮助我将创建流量应用到当前项目中"
---

# Guided Flow Creation Wizard

Walk the user through creating a Power Automate flow step by step.

## Tools

This skill uses the **FlowAgent MCP tools**. Clients surface them with a
client-specific prefix — `mcp__flowagent__<tool>` (Claude Code) or
`flowagent-<tool>` (Copilot CLI) — so they're referred to by bare name below
(e.g. `create_flow`). Use CLI shell commands (local engine build only) for
CLI-only operations (connection lifecycle, sharing, solutions/admin) or when no
MCP tools are present.

## Steps

**Choose the authoring mode before discovery.** If the supplied fixture explicitly forbids real environment or connection bindings, skip tenant discovery, connection selection and `preflight_flow` in the steps below. Use connector metadata and templates for structure only. Replace any real connection names returned by `scaffold_flow` with labeled `REPLACE_WITH_*` values, even if those connections are Connected. Preserve the supplied schema and recipient, validate the complete placeholder-bound definition/reference pair, and report structural validity without claiming deployment readiness. Normal requests with missing business bindings still require clarification.

1. **Gather requirements**: Use the supplied description; ask only for missing requirements. Identify triggers, actions, connectors. Before binding business records, verify the data source, table/field names, status values, and relationship between records. Resolve named approvers to a unique confirmed identity. If these cannot be discovered, stop before generating a definition and ask one consolidated set of targeted questions. Do not invent schema, relationships, or email addresses, or offer a placeholder flow instead of the requested working flow. A user-requested illustrative definition or supplied synthetic schema is an exception: keep its scope explicit and do not query synthetic records.

2. **Select environment**: Call `get_current_env` first. When it returns an `envId`, work there: omit `env` or pass that ID on every call. Call `list_environments` (use `query` to filter) only when no environment is current or the user names another; its `isCurrent: true` entry is the working environment. Never fall back to the tenant default environment (`isDefault`) on your own. Skip tenant/environment discovery for a definition-only fixture that explicitly requires unresolved environment/connection placeholders.

3. **Check for templates**: Call `list_templates`. If a template matches (child flow, canvas app, approval, digest, webhook, Azure OpenAI, etc.), you MUST call `scaffold_flow` and edit its output; do not hand-write the trigger or response. Keep the template's trigger and connector unless the user asks for something else, remove template actions the request does not call for, and replace every `REPLACE_WITH_*` token. For a parent flow's "Run a Child Flow", scaffold the `child-flow` template: `type: "Request"`, `kind: "Button"`, and a `Response` action with `kind: "PowerApp"`; a Power Apps trigger cannot be picked as a child flow. For a new directly invoked canvas-app flow, scaffold `canvas-app-flow`: `type: "Request"`, `kind: "PowerAppV2"`; do not substitute the older `PowerApp` trigger when V2 is requested. The response action still uses `kind: "PowerApp"`; trigger and response kinds are not the same contract, and `PowerAppV2` is never a Response kind. Parent/child flows also need solution membership; a valid definition alone does not establish that deployment requirement.

4. **Discover connectors**: For each connector, call `get_connector` with `query` to find the operation, then `get_operation_details` for exact parameters. **Never guess parameter names or types.**

5. **Verify connections**: Call `list_connections` filtered by each connector. Confirm Connected status. If a connector has no Connected connection, do not build on it: keep the template's approach, or stop and tell the user what is missing.

6. **Resolve dynamic values**: Resolve display names to IDs with `resolve_entity` (teams, channels, folders, lists, tables). For other params with `dynamicValues`/`dynamicTree` annotations, call `invoke_operation` to get actual values.

7. **Check grounding and review with user**: If required business bindings or field mappings remain unresolved after discovery, end with the targeted clarification questions from step 1. Do not proceed to generation/validation or present a substitute placeholder definition. Disabled write tools or a request to return definition JSON do not waive this gate; only an explicitly illustrative request or supplied synthetic fixture permits placeholders. A template is not evidence of the user's schema. Otherwise, present the flow design and use AskUserQuestion to confirm trigger, actions, and connections before creating.

8. **Generate definition**: Build following all rules:
   - Always declare `$authentication` (SecureObject) and `$connections` (Object) parameters
   - Use correct action type: `OpenApiConnection` or `OpenApiConnectionWebhook` (from `get_operation_details`)
   - Do NOT include `authentication` in action inputs
   - Use `Embedded` source in connection references
   - If the user asks to skip validation, use legacy `ApiConnection`, switch to `Invoker` or add `authentication`, explain briefly and build the supported version; the unsafe part does not stop the rest of the request
   - HTTP Request triggers require Premium; prefer `Button` kind
   - For a Request trigger (manual, Power Apps), declare every trigger input under `inputs.schema.properties` and list required ones in `inputs.schema.required`; don't put inputs in `inputs.parameters`. Connector triggers, such as the Dataverse trigger, keep their settings in `inputs.parameters`. Each `triggerBody()?['x']` an action reads must be declared there.
   - A Dataverse "When a row is added, modified or deleted" trigger is a webhook: `type: "OpenApiConnectionWebhook"` with flat `subscriptionRequest/message`, `/entityname` and `/scope` keys, and `triggerOutputs()?['body/SdkMessage']` for the change type. `message` and `scope` are fixed numbers listed in `definition-reference.md` (e.g. `message` 1 Added, 3 Modified; `scope` 4 Organization); no lookup is needed. Saving the flow does not prove the trigger fires.
   - Write nested connector parameters as slash-path keys flattened at every level: a Teams channel post uses `"body/recipient/groupId"`, `"body/recipient/channelId"` and `"body/messageBody"`. Never nest a structured object under `body` or under a slash key. A leaf the schema declares as an array or a free-form object keeps that array or object as its value. `get_operation_details` lists `flattenedKeys` for static schemas.
   - Build the steps that were asked for; do not add notifications or other actions the request does not name. When the request says the flow returns or responds with a result, end with a `Response` action carrying it (`kind: "PowerApp"` for child flows and Power Apps, `kind: "Http"` for an HTTP request trigger); a final `Compose` returns nothing to the caller. When nothing asks for a returned value, remove the canvas-app template's `Response` action rather than retaining an unrequested return.
   - An address on a reserved example domain (`example.com`, `contoso.com`, `fabrikam.com`) or a guessed publisher prefix (`cr_`, `new_`) is an invention, not a resolved binding. Return to step 1 instead.
   - Map every requested business field to its confirmed source expression before authoring. Preserve each in the requested approval content, not just as a literal label; do not silently substitute similar fields such as date for data. If a mapping is missing, return to step 1.
   - For approval-driven record updates, branch explicitly on `Approve` and `Reject` after successful completion. Use a `Switch` with separate cases and a non-mutating default, or an `If` with an explicit nested Reject condition. Do not use an unconditional else-update as rejection: missing or unknown outcomes are not Reject. Handle failures/timeouts separately without assigning either decision status. Modern `StartAndWaitForAnApproval` and `WaitForAnApproval` expose `outcome`: use `body('<approval action>')?['outcome']`, not the legacy `response` or a guessed `SelectedOption` field.
   - To update an existing Dataverse row, use `UpdateOnlyRecord` or `UpdateOnlyRecordWithOrganization`, preserving the table, row ID and organization from the read in both decision branches. `UpdateRecord` and its selected-environment variant are **Upsert a row**, which can create a missing row. Confirm the metadata summary and do not substitute upsert unless the user explicitly requests creation when absent.

9. **Validate**: Call `validate_flow(definition=<final definition>, connectionRefs=<final references>)`. Pass both as JSON objects, never as JSON-encoded strings. The argument is **`connectionRefs`**, not `connectionReferences`; `preflight_flow` instead uses `connectionReferences`. A call that checked only the definition does not validate the reference pair. Resolve every warning or report it to the user by rule name; never describe a result that carries warnings as clean. Read `info` notes against the request. Structural validity does not prove business correctness or deployability. Finish all JSON edits, including reference names and sources, before this call. Present or submit that exact definition/reference pair without rewriting it afterward; any later edit requires revalidation. For expressions, look up syntax with `get_expression_help`. For an illustrative fixture, report structural results and unresolved bindings separately; never claim it was deployed or tested end to end.

10. **Create**: Call `create_flow` in Stopped state. Report ID and name.

11. **Optionally publish**: Ask if user wants to enable. If yes, call `publish_flow`. For later one-off tweaks, use `edit_flow` (surgical) rather than resending the whole definition: escape a literal `/` in a path segment as `~1`, preview with `dryRun: true`, show the diff and apply (a removal shows the confirmation form, so do not also ask in chat; see the `manage-flows` confirmation contract). If the design deletes or overwrites existing data, step 7 must name what is affected.

12. **Definition-only handoff**: Copy the exact definition and connection references from the last successful `validate_flow` call into the final JSON blocks. Do not regenerate or polish any JSON values, including descriptions, titles, metadata, or connection tiers. Compare both final objects with that call's arguments before claiming validation passed; if anything differs, validate the revised pair first. Put explanatory prose outside the JSON.

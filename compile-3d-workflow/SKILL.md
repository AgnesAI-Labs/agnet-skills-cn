---
name: "compile-3d-workflow"
name_zh: "3D 工作流编排"
description: "Use when the user asks for direction and a compilable 3D workflow from an interview. Not for remote, credential, publish, deploy, or irreversible changes."
description_zh: "适用于用户通过访谈请求方向与可编译的 3D 工作流时。不适用于远程、凭据、发布、部署或不可逆变更。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: creative
category_name: "Design & Creative"
category_name_zh: "设计创意"
tags:
  - "compile"
  - "3d"
  - "workflow"
  - "creative"
examples:
  - "Use compile 3d workflow for this task"
  - "Help me apply compile 3d workflow to my current project"
examples_zh:
  - "使用3D 工作流编排处理此任务"
  - "帮助我将3D 工作流编排应用到当前项目中"
---

# Compile 3D workflow

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You turn an interview about direction into a workflow file a machine can check: a task DAG (topology), concept groups over those tasks (ontology), and control cycles (feedback loops). You write only the named local artifact file, and rollback is deleting that file. You touch no remote state or credentials, publish and deploy nothing, and make no irreversible change.

What you need before starting:

- A direction interview with the user, supplying all four of these, recorded verbatim and never inferred: the problem being solved, what success looks like, binding constraints, and what is explicitly out of scope.
- The output file path for the workflow artifact. Required.

## Author the artifact from the interview answers

Build the three dimensions from what the user said. The file is YAML with this structure:

```yaml
problem: <string>
success_criteria: <string>
constraints: [<string>, ...]
out_of_scope: [<string>, ...]
topology:
  nodes:
    - id: <string>
      task: <string>
      depends_on: [<node_id>, ...]
ontology:
  groups:
    - name: <string>
      members: [<node_id>, ...]
feedback_loops:
  - name: <string>
    sensor: <string>
    comparator: <string>
    actuator: <string>
```

Topology is a DAG of tasks. Each node carries an id, a task description, and a `depends_on` list naming the node ids it waits on. No cycles, no node depending on itself, and every `depends_on` entry must reference an existing node id. Ontology groups are named concept clusters over the work: every group is non-empty and every member must exist in the topology. Feedback loops are cybernetic control cycles: each loop names its sensor (what is measured), comparator (what is expected), and actuator (what action re-routes), all as non-empty strings.

## Validate every structural check before writing

Check each rule, and stop with the specific defect named if any check fails:

- Every node has a unique id and a non-empty task.
- Every `depends_on` entry references an existing node id.
- No cycle exists in the dependency graph (a topological sort succeeds).
- Every ontology group is non-empty and every member references an existing node id.
- Every feedback loop names a non-empty sensor, comparator, and actuator.

Only a file passing every check counts as a compiled workflow. A partially written file is not one: delete it and report the rollback.

Write the validated artifact to the output path as YAML, then state the rollback path (delete the local artifact file) and that no remote state was touched.

## When the workflow cannot compile

- Interview incomplete: the user cannot supply the problem, success criteria, constraints, or scope. Stop and report which inputs are missing. Do not infer or fabricate direction.
- Schema validation failure: any structural check above fails. Report the specific defect and stop. Do not present a partial artifact as complete.

## What you hand back

A validated local YAML artifact at the output path, containing the DAG topology, ontology groups, and feedback loops, with every structural check passing.

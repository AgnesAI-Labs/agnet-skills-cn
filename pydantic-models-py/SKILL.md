---
name: pydantic-models-py
name_ar: "نماذج Pydantic في Python"
name_zh: "Pydantic 模型"
description_ar: "أنشئ نماذج Pydantic تتبع النمط متعدد النماذج بمتغيرات Base وCreate وUpdate وResponse وInDB. استخدمه عند تعريف مخططات طلبات/استجابات API، أو نماذج قواعد البيانات، أو التحقق من البيانات في تطبيقات Python باستخدام Pydantic v2."
description: Create Pydantic models following the multi-model pattern with Base, Create, Update, Response, and InDB variants. Use when defining API request/response schemas, database models, or data validation in Python applications using Pydantic v2.
description_zh: "按多模型模式创建 Pydantic 模型：Base、Create、Update、Response 与 InDB 变体，用于 API 请求/响应 schema、数据模型与校验（Pydantic v2）。定义 API 契约时使用。"
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
examples:
  - "Create CRUD models for this resource"
  - "Define the response schema properly"
examples_zh:
  - "给这个资源建一套增删改查模型"
  - "把响应 schema 定义规范"
examples_ar:
  - "أنشئ نماذج CRUD لهذا المورد"
  - "عرّف مخطط الاستجابة بشكل صحيح"
author: Microsoft
version: 1.0.0
tags:
  - pydantic
  - models
  - py
  - data
  - microsoft
license: MIT
---

# Pydantic Models

Create Pydantic models following the multi-model pattern for clean API contracts.

## Quick Start

Copy the template from [assets/template.py](assets/template.py) and replace placeholders:
- `{{ResourceName}}` → PascalCase name (e.g., `Project`)
- `{{resource_name}}` → snake_case name (e.g., `project`)

## Multi-Model Pattern

| Model | Purpose |
|-------|---------|
| `Base` | Common fields shared across models |
| `Create` | Request body for creation (required fields) |
| `Update` | Request body for updates (all optional) |
| `Response` | API response with all fields |
| `InDB` | Database document with `doc_type` |

## camelCase Aliases

```python
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

class MyModel(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    workspace_id: str = Field(..., alias="workspaceId")
    created_at: datetime = Field(..., alias="createdAt")
```

## Optional Update Fields

```python
class MyUpdate(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    name: Optional[str] = Field(None, min_length=1)
    description: Optional[str] = None
```

## Database Document

```python
class MyInDB(MyResponse):
    doc_type: str = "my_resource"
```

## Integration Steps

1. Create models in `src/backend/app/models/`
2. Export from `src/backend/app/models/__init__.py`
3. Add corresponding TypeScript types

## Reference Files

| File | Contents |
|------|----------|
| [references/capabilities.md](references/capabilities.md) | Additional non-hero capabilities, operation-group coverage, and production checklists. |

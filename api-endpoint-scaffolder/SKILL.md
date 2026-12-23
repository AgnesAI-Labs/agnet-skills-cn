---
name: api-endpoint-scaffolder
name_ar: "هيكلة نقاط نهاية API"
description: >-
  Generate REST API endpoints with proper structure, validation, error handling,
  and types. Use when creating new API routes, endpoints, or backend services.
author: OneWave-AI
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - api
  - endpoint
  - scaffolder
examples:
  - Use api endpoint scaffolder for this task
  - Help me apply api endpoint scaffolder to my current project
name_zh: "API 端点脚手架"
description_ar: "يولّد نقاط نهاية REST API بهيكل سليم وتحقق ومعالجة أخطاء وأنواع. يُستخدم عند إنشاء مسارات API أو نقاط نهاية أو خدمات خلفية جديدة."
description_zh: >-
  按最佳实践生成 REST API 端点代码，包含输入校验、错误处理、类型定义和正确的 HTTP 状态码，支持 Next.js App Router、Express、FastAPI 等框架。
examples_zh:
  - "在 Express 里给商品模块新增一个带 Zod 校验的 POST 创建接口"
  - "用 Next.js App Router 搭一个用户查询端点，包含错误处理和类型定义"
examples_ar:
  - "استخدم هيكلة نقاط نهاية API لهذه المهمة"
  - "ساعدني في تطبيق هيكلة نقاط نهاية API على مشروعي الحالي"
---

# API Endpoint Scaffolder

## Instructions

When creating a new API endpoint:

1. **Identify the framework** (Express, Next.js, FastAPI, etc.)
2. **Determine HTTP method** (GET, POST, PUT, PATCH, DELETE)
3. **Define request/response types**
4. **Implement with best practices**

## Templates

### Next.js App Router (TypeScript)

```typescript
// app/api/[resource]/route.ts
import { NextRequest, NextResponse } from 'next/server';
import { z } from 'zod';

const RequestSchema = z.object({
  // Define your schema
});

export async function GET(request: NextRequest) {
  try {
    const { searchParams } = new URL(request.url);
    // Implementation
    return NextResponse.json({ data }, { status: 200 });
  } catch (error) {
    console.error('[API] Error:', error);
    return NextResponse.json(
      { error: 'Internal server error' },
      { status: 500 }
    );
  }
}

export async function POST(request: NextRequest) {
  try {
    const body = await request.json();
    const validated = RequestSchema.parse(body);
    // Implementation
    return NextResponse.json({ data }, { status: 201 });
  } catch (error) {
    if (error instanceof z.ZodError) {
      return NextResponse.json(
        { error: 'Validation failed', details: error.errors },
        { status: 400 }
      );
    }
    return NextResponse.json(
      { error: 'Internal server error' },
      { status: 500 }
    );
  }
}
```

### Express (TypeScript)

```typescript
import { Router, Request, Response, NextFunction } from 'express';
import { z } from 'zod';

const router = Router();

const CreateSchema = z.object({
  // Define schema
});

router.post('/', async (req: Request, res: Response, next: NextFunction) => {
  try {
    const data = CreateSchema.parse(req.body);
    // Implementation
    res.status(201).json({ success: true, data });
  } catch (error) {
    next(error);
  }
});

export default router;
```

## Best Practices

1. **Always validate input** using Zod, Yup, or similar
2. **Use proper HTTP status codes**:
   - 200: Success
   - 201: Created
   - 400: Bad Request
   - 401: Unauthorized
   - 403: Forbidden
   - 404: Not Found
   - 500: Server Error
3. **Log errors** but don't expose internals to clients
4. **Use consistent response format**
5. **Add rate limiting** for public endpoints
6. **Document with OpenAPI/Swagger** when possible

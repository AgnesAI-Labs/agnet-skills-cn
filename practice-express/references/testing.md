# Express testing

Grounded on 2026-12-12.

Read this when the task writes or repairs tests. The project gate and the `supertest` mandate stay in `SKILL.md`.

## Test tools

Drive the exported `app` with `supertest` in process. Never bind a port in tests. <https://github.com/forwardemail/supertest/releases/tag/v7.3.2>

```js
const request = require("supertest");
const app = require("../app");
await request(app)
  .get("/calendar")
  .expect(200)
  .expect("Content-Type", /json/)
  .expect((res) => {
    if (!Array.isArray(res.body)) throw new Error("calendar must return a JSON array of events");
  });
```

Use these patterns for the branches that happy-path tests miss.

```js
const buf = Buffer.from("fake-image");
await request(app)
  .options("/products/1")
  .set("Origin", "https://shop.example")
  .set("Access-Control-Request-Method", "PATCH")
  .expect(204)
  .expect("Access-Control-Allow-Origin", "https://shop.example");
await request(app)
  .post("/profile")
  .attach("avatar", buf, "a.png")
  .expect(201)
  .expect((res) => {
    if (res.body.avatar !== "a.png") throw new Error("profile must store the uploaded avatar name");
  });
```

## Test smells specific to this stack

| Smell | Why it fails | Fix | Source |
|---|---|---|---|
| `app.listen` inside test files | Binds a port, flakes under parallel runs | Import the exported `app` and pass it to `supertest` | <https://github.com/forwardemail/supertest/releases/tag/v7.3.2> |
| No preflight case for a CORS route | Browser `OPTIONS` fails while `curl` works | Add an `OPTIONS` case asserting the allow headers | <https://expressjs.com/en/resources/middleware/cors/> |
| No error branch for an upload route | `MulterError` paths run untested in production | Post an oversized file and assert the `LIMIT_FILE_SIZE` branch | <https://expressjs.com/en/resources/middleware/multer/> |
| No case for unknown routes on a JSON API | Clients receive the default HTML page instead of the API error shape | Add a final 404 middleware returning the API shape and assert it | <https://expressjs.com/en/advanced/best-practice-security/> |
| `multer.any()` or global upload middleware | Unexpected routes accept files from any client | Attach upload middleware only to routes that handle files | <https://expressjs.com/en/resources/middleware/multer/> |
| Asserting exact production error HTML | The default handler hides the stack in production, so bodies differ by `NODE_ENV` | Assert status codes and JSON shape, not body text | <https://expressjs.com/en/5x/guide/error-handling/> |

Static checks that catch these smells:

```
rg "app\.listen" test
rg "multer\.\w+\(\)\)" src --glob '!*route*'
```

## Sources

- `supertest` driving the app in process: <https://github.com/forwardemail/supertest/releases/tag/v7.3.2>
- CORS preflight handling: <https://expressjs.com/en/resources/middleware/cors/>
- Multer error codes and per-route use: <https://expressjs.com/en/resources/middleware/multer/>
- Custom 404 handler example: <https://expressjs.com/en/advanced/best-practice-security/>; default handler HTML body: <https://expressjs.com/en/5x/guide/error-handling/>

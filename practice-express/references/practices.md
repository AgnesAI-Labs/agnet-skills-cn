# Express practices

Grounded on 2026-12-12.

These pairings apply when reviewing Express code or designing routes and middleware. Everyday handler forms and breaking API changes stay in `SKILL.md`.

## Router and middleware pairings

| Bad practice | Best practice | Failure it causes | Source |
|---|---|---|---|
| All routes on one `app` object in a single file | One `Router` per domain, mounted with `app.use("/calendar", router)` | Unrelated routes share files and cannot be tested or moved alone | <https://expressjs.com/en/5x/api/router/> |
| Child router reads parent `req.params.userId` with default options | `express.Router({ mergeParams: true })` so parent params stay visible | Child handler sees `undefined` for parent params | <https://expressjs.com/en/5x/api/express/> |
| Per-request data on `app.locals` | `res.locals` for request data, `app.locals` for app lifetime data | One request renders with data from another request | <https://expressjs.com/en/5x/api/response/> |
| Directory URL treated as a file URL on a static mount | Know `redirect` defaults to `true` for directory paths, or set `{ redirect: false }` | Clients follow an unexpected 301 for directory paths | <https://expressjs.com/en/5x/api/express/> |
| Default query parser while reading nested filters | `app.set("query parser", "extended")` only when nesting is needed | `filter[status]` arrives as a flat string key instead of an object | <https://expressjs.com/en/5x/api/application/> |
| Guard middleware on a narrow inner path above a sub-app | Apply the guard to the full mount path of the sub-app | Requests reach the sub-app without passing the guard | <https://expressjs.com/en/5x/api/application/> |
| Assuming `/Foo` differs from `/foo`, or `/foo/` differs from `/foo` | Set `caseSensitive` and `strict` on `express.Router` explicitly | Routes match or miss in ways the tests did not predict | <https://expressjs.com/en/5x/api/router/> |

```js
const express = require("express");
const app = express();
const router = express.Router({ mergeParams: true });
router.get("/comments", (req, res) => {
  res.send(req.params.userId);
});
app.use("/user/:userId", router);
```

## Sources

- Router mounting, mini-app behavior, and `mergeParams`: <https://expressjs.com/en/5x/api/router/>
- `Router` options `mergeParams`, `caseSensitive`, `strict`: <https://expressjs.com/en/5x/api/express/>
- `res.locals` lifetime and user input warning: <https://expressjs.com/en/5x/api/response/>
- `express.static` `redirect` for directory paths: <https://expressjs.com/en/5x/api/express/>
- `query parser` setting values: <https://expressjs.com/en/5x/api/application/>
- Sub-app settings inheritance and guard mount path: <https://expressjs.com/en/5x/api/application/>

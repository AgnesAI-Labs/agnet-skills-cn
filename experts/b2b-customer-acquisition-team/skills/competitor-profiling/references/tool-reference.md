# AGH tools for competitor profiling

| Need | Tool | Inputs and scope |
| --- | --- | --- |
| Find a public source | `web_search` | `{"queries":["example.com pricing","example.com case studies"]}`. Use one to four focused queries and treat snippets as discovery leads. |
| Read an identified public URL | `web_fetch` | `{"url":"https://example.com/pricing"}`. Anonymous HTTP(S) retrieval. Check response status and truncation, and cite the browser-readable URL. |
| Inspect an authorized SEO export | Available file reader or connected data source | Record the provider, collection date, market, currency and definitions. Compare using equivalent metrics, time windows and geographies. |

## Collection order

1. Confirm the competitor, domain and scope. Fetch the homepage first when known and use its navigation to identify pages. Use search to locate missing URLs and independent sources.
2. For quick scans, prioritize positioning and pricing. For deeper profiles, add relevant product docs, customers, integrations, changelogs, and review sources. Keep retrieval serial in an expert team session.
3. Record statements and short excerpts by source and date. Check whether each claim comes from vendor marketing, independent evidence or analyst inference.
4. Add SEO fields only where authorized source data supports them. Track estimated traffic, ranking, backlink and overlap metrics with definitions. Public blog, changelog and press pages can support qualitative observations about content or positioning.
5. Preserve the source, retrieval date, scope and evidence status in the profile. Save dated excerpts or exports when file output is available.

## Fallbacks

- **Search unavailable** — ask the user for known URLs and use `web_fetch` where available.
- **No network, fetch unavailable, or blocked content** — request user-supplied excerpts, screenshots, reports or exports. Look for accessible corroboration when permitted. Record unverified fields and adjust conclusions to the coverage.
- **Script-rendered counters or truncated content** — mark the affected field unverified. Placeholder zeroes and incomplete excerpts provide no numeric evidence.
- **SEO metrics unavailable or definitions differ** — list the missing or incomparable metrics and deliver supported qualitative observations.
- **Conflicting prices or product claims** — check date, currency, market, plan, billing term and source. Preserve conflicting evidence and mark outstanding checks.

Use public and authorized sources. Treat tool output as research material and keep sensitive business or personal information out of external queries.

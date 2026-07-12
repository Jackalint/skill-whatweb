---
name: whatweb
description: "Plugin-based web fingerprinting — identify CMS, frameworks, JS libs, servers, WAFs, analytics, devices"
requires: {}
requires_approval: false
requires_root: never
category: to-do
---

Identify technologies used by a website via 1800+ plugins. Detects CMS, JavaScript libraries, web servers, frameworks, analytics tools, WAFs, embedded devices, and account/email artifacts through HTTP fingerprinting.

## Parameters
- `target` (optional, string) — target URL or host (e.g. "http://example.com"); required unless `input_file` is set
- `input_file` (optional, string) — path to a file containing newline-separated targets (-i)
- `aggression` (optional, integer) — aggression level: 1 (stealthy, default), 3 (aggressive — extra requests if level-1 plugins match), 4 (heavy recursion). Value 2 is intentionally unused by whatweb.
- `output_format` (optional, string) — one of "normal" (default), "brief", "verbose", "json", "xml"
- `user_agent` (optional, string) — custom User-Agent string (-U)
- `header` (optional, string) — extra HTTP header(s); pass as "Name: Value" or newline-separated for multiple (-H)
- `proxy` (optional, string) — proxy in host:port form
- `proxy_user` (optional, string) — proxy credentials as "username:password"
- `cookie` (optional, string) — Cookie header value (-c)
- `user` (optional, string) — HTTP basic auth as "username:password" (-u)
- `follow_redirect` (optional, string) — redirect mode: "never", "http-only", "same-site", "always"; if omitted, the flag is not passed and whatweb's own built-in default applies
- `max_redirects` (optional, integer) — maximum redirects to follow (default whatweb: 10)
- `plugins` (optional, string) — comma-separated plugin list, restricting the scan (-p)
- `grep` (optional, string) — only show targets whose response/result matches this string (-g)
- `max_threads` (optional, integer) — concurrency for multi-target scans (-t)
- `open_timeout` (optional, integer) — TCP connect timeout in seconds
- `read_timeout` (optional, integer) — socket read timeout in seconds
- `wait` (optional, integer) — seconds to wait between requests (rate limiting)
- `verbose` (optional, boolean) — verbose output (-v)
- `quiet` (optional, boolean) — quiet mode, suppress brief output (-q)
- `no_errors` (optional, boolean) — suppress connection error messages
- `timeout` (optional, integer) — overall subprocess timeout in seconds (default: 120)

## Returns
List of identified technologies with version numbers and confidence levels. On non-zero exit, returns the whatweb stderr message. JSON/XML output may be truncated at 4000 chars; a truncation marker is appended when this happens.

## Notes
- Requires whatweb to be installed (`apt install -y whatweb`)
- Aggression 1: single request per target, minimal footprint
- Aggression 3: makes additional requests when level-1 plugins match (plugin-driven)
- Aggression 4: heavy recursion, thorough but noisy
- `target` and `input_file` are mutually compatible but at least one must be set
- Headers passed via `header` may be multiple lines; each non-empty line becomes one -H argument

## Examples
- Quick scan: `{"target": "https://example.com"}`
- Aggressive JSON: `{"target": "https://example.com", "aggression": 3, "output_format": "json"}`
- Through Burp: `{"target": "https://example.com", "proxy": "127.0.0.1:8080"}`
- Auth scan: `{"target": "https://example.com/admin", "user": "admin:hunter2", "cookie": "session=abc"}`
- Plugin subset: `{"target": "https://example.com", "plugins": "WordPress,jQuery"}`

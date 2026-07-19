A plain-text web server access log is waiting for you at `/app/access.log`. Each
line is a standard Apache/NGINX "combined"-style entry that begins with the
client IP address and contains a quoted request line such as
`"GET /index.html HTTP/1.1"`.

Read that log and write a small summary report as a single JSON object to the
absolute path `/app/report.json`. The object must contain exactly these three
keys:

- `total_requests` (integer): the number of request lines in the log. Blank
  lines do not count as requests.
- `unique_ips` (integer): how many distinct client IP addresses appear (the IP
  is the first whitespace-separated field on each line).
- `top_path` (string): the request path (the second token inside the quoted
  request line, e.g. `/index.html`) that appears in the most requests. If two
  paths tie, any one of the tied paths is acceptable.

The file must be valid JSON that parses into an object with those keys and no
others required.

Success criteria:

1. A file exists at `/app/report.json` and its contents parse as a single JSON
   object.
2. `total_requests` equals the number of request lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the request path that occurs most frequently in the log.

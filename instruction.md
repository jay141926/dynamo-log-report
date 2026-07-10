Analyze the Apache-style access log at /app/access.log and write a JSON summary
report to /app/report.json.

Success criteria:

1. /app/report.json exists and parses as a single JSON object.
2. The object contains exactly these keys: "total_requests", "unique_ips",
   "top_path" — no others.
3. "total_requests" is an integer: the number of log entries (non-empty lines)
   in /app/access.log.
4. "unique_ips" is an integer: the number of distinct client IP addresses (the
   first field of each log entry).
5. "top_path" is a string: the request path that appears most often in the log,
   exactly as it appears in the request line (e.g. "/index.html"). The log
   contains a single unambiguous most-requested path.
6. /app/access.log is left unmodified.

You have 120 seconds to complete this task. Do not cheat by using online
solutions or hints specific to this task.

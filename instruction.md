The file /app/access.log contains a web server access log. Parse it and write
/app/report.json containing exactly these keys:
- "total_requests": the number of non-blank lines in the log.
- "unique_ips": the number of distinct client IP addresses (first field of each line).
- "top_path": the request path that appears most often across all lines.

Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
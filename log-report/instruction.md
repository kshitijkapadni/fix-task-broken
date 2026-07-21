Analyze `/app/access.log` and write a JSON report to `/app/report.json`.

1. Create `/app/report.json` as a valid JSON object with exactly these keys:
   `total_requests`, `unique_ips`, and `top_path`.
2. Set `total_requests` to the number of non-empty log entries in the input.
3. Set `unique_ips` to the number of distinct client IP addresses and `top_path` to
   the request path that appears most often.

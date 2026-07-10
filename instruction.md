Analyze the Apache-style access log located at /app/access.log.

Generate a JSON report and write it to:

/app/report.json

The report must contain exactly these keys:

- total_requests
- unique_ips
- top_path

Success criteria:

1. Create the output file at /app/report.json.
2. The output must be valid JSON.
3. total_requests equals the total number of requests in the log.
4. unique_ips equals the number of distinct client IP addresses.
5. top_path equals the most frequently requested request path.
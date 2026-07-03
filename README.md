# log-report

Parses a web server access log at /app/access.log and writes a summary to
/app/report.json containing total_requests, unique_ips, and top_path.

## Environment
Python 3.13 slim, single Dockerfile shared by agent and verifier.

## Verification
tests/test_outputs.py recomputes the expected values independently from
access.log and asserts an exact match against the agent's report.json output.
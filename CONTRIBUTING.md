# Contributing
1. Copy TEMPLATE.md into playbooks using the next PB number. Verify the mapping against the ATLAS release linked in README.
2. Copy a case into cases with the matching ID. Use JSON-compatible YAML, two values below threshold and three at or above it. Include equality. Use only fictional measurements and never include secrets, real targets, personal records or attack payloads.
3. Add an index row. Run the three modes in README for your case. Expect one miss, one late delivery, then a clean run. Run python runner.py all.
4. Submit a pull request with the signal rationale, limitations and sanitized counts. Ask another person to reproduce the result before merging. Keep generated logs out of version control.

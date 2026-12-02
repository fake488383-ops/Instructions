# Logs

Stores Testing Engine operational logs.

- Keep all logs inside this directory.
- Use a configurable retention period of **30 days by default**.
- Automatically delete expired log files at Testing Engine startup and during periodic cleanup.
- Never delete an active log file or files outside this directory.
- Rotate or size-limit logs to prevent unbounded growth.
- Redact credentials, tokens, private keys, passwords, and sensitive payloads.
- Keep timestamps and useful event context for current operational troubleshooting.
- Retention cleanup must not remove configuration, source code, or other non-log files.

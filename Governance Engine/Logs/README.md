# Logs

Stores Governance Engine operational log artifacts only.

- Keep generated logs inside this directory; never put source code, configuration, project documents or user files here.
- Retention is configurable in `Engine/engine_config.json`: routine logs 30 days, failure logs 90 days, and critical/security/audit logs 180 days.
- `retention.py` performs a dry-run scan by default. It only considers approved log extensions and never removes Markdown documentation.
- The active host must schedule the utility and invoke `--apply` to perform cleanup. No background scheduler is bundled or claimed as active.
- Active-run and unresolved-incident filename patterns are protected. Review the dry-run output and preserve any operationally important evidence.
- Cleanup is restricted to this Logs directory; paths outside it are rejected.
- Redact credentials, tokens, private keys, passwords and sensitive payloads before writing logs.
- Retention applies to generated log artifacts only, never to project source, Engineer profiles, framework documentation or configuration.

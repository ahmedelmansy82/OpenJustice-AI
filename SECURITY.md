# Security policy

## Supported scope

Version 0.1.0 is a local demonstration only. It is not hardened or approved for exposure to the public internet.

The local server binds to 127.0.0.1. It allows a fixed asset list and rejects unknown endpoints, unexpected hosts/origins, unsupported types, invalid fields and oversized request bodies. It sends no-store and restrictive browser security headers. Do not enable public port forwarding, add confidential datasets, or connect to production databases.

## Reporting

Use GitHub's private vulnerability reporting if enabled. If unavailable, open a minimal issue asking maintainers for a secure reporting channel, without including exploit details or personal information. Do not post secrets or actual beneficiary records.

Before any deployment, an independent threat model, security assessment, accessibility audit, incident response plan and jurisdiction-specific privacy/legal review are required. A vulnerability report or passing tests does not imply certification.

# Architecture

## Current implementation (v0.1.0)

```text
Browser (Arabic / English)
       | structured choices only
       v
Local HTTP server (127.0.0.1)
       | strict schema: language, topic, urgent
       v
Deterministic navigator (Python)
       | urgent flag overrides ordinary topic
       v
Curated referral text + human-review notice + context link
```

The core in `src/openjustice/navigator.py` can be reused without starting a web server. The server exposes only three static assets and a bounded JSON endpoint. The browser sends only approved enumerated values and a boolean. The app does not store requests, use external model APIs, or load third-party scripts. Clicking a contextual source link is an intentional external navigation.

## Planned design (not implemented)

1. **Curated public source registry:** jurisdiction, authorized source, publication and review dates, license and exact provenance.
2. **Retrieval layer:** Arabic-aware search, version freshness and source ranking; no retrieval from private judicial records.
3. **Optional AI adapter:** bounded queries, no direct tool execution, no unreviewed model output; deterministic fallback when provenance cannot be established.
4. **Verification and abstention:** citation entailment, conflict handling, uncertain jurisdiction, stale source gates, failure disclosure.
5. **Human navigation:** verified referral directory where permitted, correction path and handoff; do not infer legal eligibility or outcomes.
6. **Safety and accessibility:** consent and minimization before any real data collection; WCAG-oriented design, adversarial tests, human review.

Future model training, fine-tuning, institutional integration and deployment are outside the current implementation. No proprietary model or dataset is bundled.

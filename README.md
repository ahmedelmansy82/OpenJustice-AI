# OpenJustice AI — Egypt

**An independent, open-source, Arabic-first access-to-justice technology initiative.**

Version 0.1.0 · Local proof of concept · Apache-2.0

OpenJustice AI aims to help people who face financial, informational and digital barriers to legal assistance find a safe first step toward human support. Its proposed focus is inclusive access to justice, beginning with family legal aid in Egypt and reusable components for Arabic-speaking contexts.

## Why this matters

The Egyptian Ministry of Justice and UNDP established a partnership in 2008 to strengthen family-court legal aid. UNDP's December 2024 evaluation reports 1,142,758 beneficiaries across the periods 2008–2012 and 2017–2023; 70% were women. A subsequent UNDP account describes a network of 44 family legal aid offices. A December 2024 memorandum of understanding emphasized further expansion and digitalization.

These are institutional programme figures, not OpenJustice AI users, downloads, adoption or impact. The project is new and has no verified external adoption figures. See [IMPACT.md](IMPACT.md) for precise sources and evidence boundaries.

## Working prototype

The repository contains a small, executable, deterministic navigator with:

- An Arabic-first, right-to-left interface with an English language option.
- Structured topic selection (family, other, unsure) and urgent-human-help routing.
- Bounded, plain-language referral suggestions, contextual source links and an explicit human-review notice.
- No account, free-text case box, identity collection, analytics, storage or external AI calls.
- Automated Python unit and HTTP integration tests.

The current release is **not an AI model, legal advice system, official service directory, emergency service, eligibility assessment, or deployed government platform**. No actual individual case records are used. The name describes the project's planned direction, not existing generative AI capabilities.

### Run locally (Python 3.10+; no dependencies)

From the repository root in Terminal:

```sh
python3 run_demo.py
```

Open [http://127.0.0.1:8765](http://127.0.0.1:8765) in a browser. Stop it with Ctrl+C. The server binds only to loopback. Do not expose it publicly. If port 8765 is occupied, run `python3 run_demo.py --port 8766` and open the printed address.

### Test

```sh
python3 -m unittest discover -s tests -v
```

See [TESTING.md](TESTING.md) for coverage and limitations.

### Repository guide

| File or directory | Purpose |
|---|---|
| [src/openjustice/](src/openjustice/) | Reusable navigation core and local web interface |
| [tests/](tests/) | Unit and local HTTP integration tests |
| [ROADMAP.md](ROADMAP.md) | Proposed six-month milestones |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Current design and planned AI architecture |
| [IMPACT.md](IMPACT.md) | UNDP evidence and proposed impact evaluation |
| [GOVERNANCE.md](GOVERNANCE.md) | Human oversight, review gates and limitations |
| [PRIVACY.md](PRIVACY.md) | Privacy and data-minimization design |
| [SECURITY.md](SECURITY.md) | Security expectations and vulnerability reporting |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Open contribution guidance |
| [LICENSE](LICENSE) | Apache License 2.0 |

## Contribution and independence

Feedback on Arabic usability, accessibility, conservative routing, software quality and privacy is welcome. Do not submit personal, judicial, beneficiary or confidential institutional data.

This is an independently proposed software initiative, informed by publicly documented access-to-justice needs. No endorsement, commissioning, partnership, deployment permission or sponsorship by UNDP, Egypt's Ministry of Justice or Anthropic is claimed. Any future institutional pilot requires separate written authorization, review and appropriate safeguards.

References: [UNDP evaluation (2024)](https://www.undp.org/egypt/publications/evaluation-report-human-rights-and-gender-perspective-establishing-legal-aid-offices-and-upgrading-dispute-settlement-offices) · [UNDP–Ministry of Justice MoU announcement](https://www.undp.org/arab-states/press-releases/undp-and-egypts-ministry-justice-sign-mou-and-launch-report-gender-and-human-rights-legal-aid) · [UN SDG 16](https://sdgs.un.org/goals/goal16).

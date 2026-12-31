# Testing and evaluation

Run all tests with Python 3.10 or newer:
```sh
python3 -m unittest discover -s tests -v
```

The automated suite covers all language/topic/urgency combinations, urgent override, human-review and notice flags, provenance boundaries, unsupported choices, extra fields, defensive copies, and localhost HTTP interactions including bad inputs, unexpected hosts/origins, size limits and security headers.

Use fictional selections for manual testing:
- Arabic family matter, no urgency: a human family legal aid referral suggestion and UNDP contextual link.
- English other matter: qualified human support; no jurisdiction or deadline decision.
- Unsure with urgency: urgent human escalation, no ordinary route or unverified contact.
- Change language or topic; reset: previous result cleared.
- Use Tab/Shift+Tab, Enter and Space; inspect right-to-left rendering and zoom.

These tests demonstrate limited software behavior, not legal accuracy, accessibility conformance, real-world impact or clinical/emergency suitability. No human usability study, full browser audit, penetration test or independent legal review is claimed.

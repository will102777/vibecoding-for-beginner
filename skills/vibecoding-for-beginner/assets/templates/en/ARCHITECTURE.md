# Architecture and data flow

**Action / version / evidence:** ___ (planned or verified?)
Input ___ → validated by ___ → processed by ___ → stored in ___ → result visible to ___.

| Module | Responsibility and limits | Inputs, outputs and errors | Existing interfaces |
| --- | --- | --- | --- |
| ___ | ___ | ___ | ___ |

- Which checks belong in the interface, server, or local tool? How does a failure appear?
- What naming, tests and compatibility rules must stay in place?

## Data and permissions

Use fictional examples and field names only. No secrets, private messages or identifying records.

| Field | Source, purpose, location, retention | Who can read, write or delete | Tests for allowed and denied access |
| --- | --- | --- | --- |
| ___ | ___ | ___ | ___ |

For outside services, record what leaves, permitted actions, cost cap, timeouts, retries and human takeover. Can the old software read changed data? Record restore evidence in the handoff.

## Decision ADR-01

Date, status and linked check: ___. Existing limitation: ___. Alternatives, chosen approach and evidence: ___. Dependency versions, upkeep and removal: ___. Revisit if ___. Keep old decisions and link their replacements.

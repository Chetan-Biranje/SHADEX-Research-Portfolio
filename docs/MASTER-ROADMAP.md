# Research ecosystem master roadmap

## Verified baseline
- 15 public repositories, 14 original synthetic lab suites and 41 offline tests verified previously.
- 28 observed hosted lab CI runs passed at the earlier baseline.
- [Gitleaks audit run](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/actions/runs/46498777754): all 15 repositories reported clean for reachable refs at the scanned snapshot.
- [Pages deployment run](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/actions/runs/46498962869): success.
- Personal OS research CI monitoring was published previously; delivery execution remains to verify.

## New advanced research tracks
| Track | Existing repository | Implementation |
|---|---|---|
| Cloud / tenant IAM | Threat-Modeling-Research | labs/test_cloud_access_policy.py |
| Container hardening | Linux-Security-Research | labs/test_container_policy.py |
| Android storage policy | Secure-Coding-Research | labs/test_mobile_storage_policy.py |
| LLM tool authorization | Application-Security-Playbooks | labs/test_ai_tool_policy.py |
| Supply-chain release policy | DevSecOps-Security-Research | labs/test_supply_chain_policy.py |

These are small offline regression examples, not full scanners, cloud emulators, device assessments, or original findings. New test outcomes require CI verification. Expand each track with authorized local environments and negative/positive controls.

## Workstreams and release gates
1. Recover original source from owned backups; record hashes, license and permission; do not publish private disclosure records.
2. Write a research question, threat model, scope, methodology and reproducible local fixtures for each track.
3. Execute unit and integration tests; record exact commit and limitations.
4. Collect only sanitized evidence; review accuracy and authorization before publication.
5. Review dependencies and full reachable history after changes; keep raw secret findings private.
6. Prepare draft article and social post; require human approval before posting.
7. Publish a reviewed prerelease with test links and limitations; no claim of production security certification.
8. Use existing n8n Personal OS for public GitHub CI summaries; confirm actual Slack/Telegram delivery using existing owner-only gates. NVD, CISA KEV, EPSS and OSV are defensive data sources, not authorization to test third-party services. Aelyrix integration remains standby until verified.
9. Maintain a versioned evidence register and reviewed public portfolio; never automatically publish vulnerability details or apply speculative remediation to production.

## Remaining dependencies
Original historical artifacts, license authorization, independent full security review, new CI and audit results, release administration access, live website content check, notification delivery and advanced integration tests.

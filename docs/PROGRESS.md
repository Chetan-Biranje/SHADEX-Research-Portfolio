# Research progress — 2026-12-01

All 15 public repositories and their README files were checked. The 14 subject repositories have newly written research protocols. All 14 have new synthetic Python labs and read-only GitHub Actions workflows; test execution and CI outcomes are not verified. No original research findings, original source code or private reports have been recovered by this update.

| Subject | Protocol | Synthetic lab and CI |
|---|---|---|
| [API-Authorization-Research](https://github.com/Chetan-Biranje/API-Authorization-Research) | Added | Added; run unverified |
| [Web-Application-Security-Research](https://github.com/Chetan-Biranje/Web-Application-Security-Research) | Added | Added; run unverified |
| [Business-Logic-Security-Research](https://github.com/Chetan-Biranje/Business-Logic-Security-Research) | Added | Added; run unverified |
| [OAuth-OIDC-Security-Research](https://github.com/Chetan-Biranje/OAuth-OIDC-Security-Research) | Added | Added; run unverified |
| [OWASP-Security-Labs](https://github.com/Chetan-Biranje/OWASP-Security-Labs) | Added | Added; run unverified |
| [DevSecOps-Security-Research](https://github.com/Chetan-Biranje/DevSecOps-Security-Research) | Added | Added; run unverified |
| [Threat-Modeling-Research](https://github.com/Chetan-Biranje/Threat-Modeling-Research) | Added | Added; run unverified |
| [Digital-Forensics-Research](https://github.com/Chetan-Biranje/Digital-Forensics-Research) | Added | Added; run unverified |
| [Linux-Security-Research](https://github.com/Chetan-Biranje/Linux-Security-Research) | Added | Added; run unverified |
| [Secure-Coding-Research](https://github.com/Chetan-Biranje/Secure-Coding-Research) | Added | Added; run unverified |
| [Python-Security-Utilities](https://github.com/Chetan-Biranje/Python-Security-Utilities) | Added | Added; run unverified |
| [Security-Recon-Research](https://github.com/Chetan-Biranje/Security-Recon-Research) | Added | Added; run unverified |
| [Bug-Bounty-Research-Notes](https://github.com/Chetan-Biranje/Bug-Bounty-Research-Notes) | Added | Added; run unverified |
| [Application-Security-Playbooks](https://github.com/Chetan-Biranje/Application-Security-Playbooks) | Added | Added; run unverified |

## Research publication process

```mermaid
flowchart TD
 A[Historical inventory] --> B[Recover original evidence]
 B --> C[Confirm scope and permission]
 C --> D[Local reproducibility and remediation tests]
 D --> E[Human review and redaction]
 E --> F[Public research publication]
 E --> G[Keep confidential evidence private]
```

## Next gates
- Recover original source and reports from authorized archives; preserve provenance.
- Test all labs and record exact output, limitations and tool versions.
- Expand the initial labs, add topic-specific diagrams, release notes, citation metadata and source-specific licensing only when rights are confirmed.
- Perform secret scanning including history before adding recovered files; obtain disclosure permission.
- Enable GitHub Pages for the static site, verify its deployment, and configure reviewed updates. No claim of a live deployment.

## Archive search update
The available historical handover and inventory were located, but original implementation files and report evidence were not established by the current search. Do not treat new synthetic examples as recovered originals. CI workflows are present; successful runs still require verification.
## Governance update
Added recovery inventory, publication review checklist, citation metadata and a read-only weekly GitHub Actions availability check. The workflow is configured for Monday 09:00 IST and manual runs. Actual workflow execution, secret scanning, release tags, GitHub Pages settings and n8n integration remain unverified or pending.

## Verified offline testing
All 14 GitHub lab blobs matched locally executed copies; 41/41 test methods passed on Python 3.13.5. See [the exact blob hashes and test counts](LOCAL-TEST-RESULTS.md). Hosted CI outcomes remain unverified. This supersedes earlier statements that local tests were not yet run.

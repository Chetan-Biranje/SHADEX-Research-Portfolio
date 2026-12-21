# Research progress — 2026-12-01

All 15 public repositories and their README files were checked. The 14 subject repositories have newly written research protocols. All 14 have new synthetic Python labs and read-only GitHub Actions workflows; offline execution passed; hosted CI outcomes are not verified. No original research findings, original source code or private reports have been recovered by this update.

| Subject | Protocol | Synthetic lab and CI |
|---|---|---|
| [API-Authorization-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/tree/main/research/API-Authorization-Research) | Added | Added; baseline offline and hosted CI passed |
| [Web-Application-Security-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/tree/main/research/Web-Application-Security-Research) | Added | Added; baseline offline and hosted CI passed |
| [Business-Logic-Security-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/tree/main/research/Business-Logic-Security-Research) | Added | Added; baseline offline and hosted CI passed |
| [OAuth-OIDC-Security-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/tree/main/research/OAuth-OIDC-Security-Research) | Added | Added; baseline offline and hosted CI passed |
| [OWASP-Security-Labs](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/tree/main/research/OWASP-Security-Labs) | Added | Added; baseline offline and hosted CI passed |
| [DevSecOps-Security-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/tree/main/research/DevSecOps-Security-Research) | Added | Added; baseline offline and hosted CI passed |
| [Threat-Modeling-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/tree/main/research/Threat-Modeling-Research) | Added | Added; baseline offline and hosted CI passed |
| [Digital-Forensics-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/tree/main/research/Digital-Forensics-Research) | Added | Added; baseline offline and hosted CI passed |
| [Linux-Security-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/tree/main/research/Linux-Security-Research) | Added | Added; baseline offline and hosted CI passed |
| [Secure-Coding-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/tree/main/research/Secure-Coding-Research) | Added | Added; baseline offline and hosted CI passed |
| [Python-Security-Utilities](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/tree/main/research/Python-Security-Utilities) | Added | Added; baseline offline and hosted CI passed |
| [Security-Recon-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/tree/main/research/Security-Recon-Research) | Added | Added; baseline offline and hosted CI passed |
| [Bug-Bounty-Research-Notes](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/tree/main/research/Bug-Bounty-Research-Notes) | Added | Added; baseline offline and hosted CI passed |
| [Application-Security-Playbooks](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/tree/main/research/Application-Security-Playbooks) | Added | Added; baseline offline and hosted CI passed |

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
- Review hosted CI outcomes; local lab execution results recorded.
- Expand the initial labs, add topic-specific diagrams, release notes, citation metadata and source-specific licensing only when rights are confirmed.
- Perform secret scanning including history before adding recovered files; obtain disclosure permission.
- Enable GitHub Pages for the static site, verify its deployment, and configure reviewed updates. No claim of a live deployment.

## Archive search update
The available historical handover and inventory were located, but original implementation files and report evidence were not established by the current search. Do not treat new synthetic examples as recovered originals. CI workflows are present; successful runs still require verification.
## Governance update
Added recovery inventory, publication review checklist, citation metadata and a read-only weekly GitHub Actions availability check. The workflow is configured for Monday 09:00 IST and manual runs. Actual workflow execution, secret scanning, release tags, GitHub Pages settings and n8n integration remain unverified or pending.

## Verified offline testing
All 14 GitHub lab blobs matched locally executed copies; 41/41 test methods passed on Python 3.13.5. See [the exact blob hashes and test counts](LOCAL-TEST-RESULTS.md). Hosted CI outcomes remain unverified. This supersedes earlier statements that local tests were not yet run.

## n8n integration status
The existing Personal OS draft was updated to monitor the 14 research subject repositories via public GitHub Actions metadata, retaining the general repository sample. Existing credentials, delivery recipients and gates were not changed. The draft was saved without new validation warnings; live execution and production publication of the changes have not been verified. No automatic disclosure or external research testing is configured.

## Integration activation update
The read-only research CI monitoring change was published in the existing Personal OS workflow. A later active-version check confirmed research coverage remains present. Actual scheduled execution is not yet verified. GitHub Pages, full history secret scanning and reviewed releases still require repository administration access. Historical repository lookups did not recover original source; unavailable URLs do not establish deletion.

## Hosted CI verification update
All 28 returned lab regression CI runs across 14 subject repositories succeeded. A preliminary credential-pattern screen of 14 technical research documents returned no matches; all 15 default branch file trees were inventoried. See [the CI links and review scope](CI-SECURITY-REVIEW.md). This supersedes previous hosted CI pending status. Comprehensive history secret scanning, Pages activation, release review, and original artifact recovery remain pending. The central health workflow has no observed runs yet.


## Current milestone — verified and pending
- 15/15 public repositories reported clean in [Gitleaks job](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/actions/runs/46498777754); scan predates the new advanced files and is not a comprehensive security certification.
- [Pages deployment run](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/actions/runs/46498962869) succeeded at its recorded revision. Current live content not independently fetched.
- [Five additional labs](ADVANCED-LABS.md) committed with five successful new hosted regression runs. 19 additional test methods defined, supplementing 41 previously locally verified tests.
- [Master roadmap](MASTER-ROADMAP.md), paper template, content draft template and draft release notes added. Actual release tags and original source recovery remain pending.
- Recent Personal OS runs reported success (execution IDs 331 and 330); these metadata alone do not prove the research monitoring branch ran or Slack/Telegram delivery succeeded.
- Fresh history scanning, authorization for recovered files, full audit, advanced integration and release review remain open. This section supersedes the earlier status snapshots.

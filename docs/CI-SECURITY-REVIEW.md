# Hosted CI and preliminary security review

## Hosted CI verification
GitHub Actions metadata returned two completed successful Synthetic lab regression runs in each of the fourteen subject repositories: 28 successful runs, zero failures among the returned runs. The central portfolio returned no workflow runs. This is a point-in-time check, not proof of future run results.

| Repository | Latest observed successful run |
|---|---|
| API-Authorization-Research | [46494001423](https://github.com/Chetan-Biranje/API-Authorization-Research/actions/runs/46494001423) |
| Web-Application-Security-Research | [46494516019](https://github.com/Chetan-Biranje/Web-Application-Security-Research/actions/runs/46494516019) |
| Business-Logic-Security-Research | [46494020923](https://github.com/Chetan-Biranje/Business-Logic-Security-Research/actions/runs/46494020923) |
| OAuth-OIDC-Security-Research | [46494532183](https://github.com/Chetan-Biranje/OAuth-OIDC-Security-Research/actions/runs/46494532183) |
| OWASP-Security-Labs | [46494525533](https://github.com/Chetan-Biranje/OWASP-Security-Labs/actions/runs/46494525533) |
| DevSecOps-Security-Research | [46494502711](https://github.com/Chetan-Biranje/DevSecOps-Security-Research/actions/runs/46494502711) |
| Threat-Modeling-Research | [46494508605](https://github.com/Chetan-Biranje/Threat-Modeling-Research/actions/runs/46494508605) |
| Digital-Forensics-Research | [46494095445](https://github.com/Chetan-Biranje/Digital-Forensics-Research/actions/runs/46494095445) |
| Linux-Security-Research | [46494538721](https://github.com/Chetan-Biranje/Linux-Security-Research/actions/runs/46494538721) |
| Secure-Coding-Research | [46494140209](https://github.com/Chetan-Biranje/Secure-Coding-Research/actions/runs/46494140209) |
| Python-Security-Utilities | [46494566288](https://github.com/Chetan-Biranje/Python-Security-Utilities/actions/runs/46494566288) |
| Security-Recon-Research | [46494547241](https://github.com/Chetan-Biranje/Security-Recon-Research/actions/runs/46494547241) |
| Bug-Bounty-Research-Notes | [46494550812](https://github.com/Chetan-Biranje/Bug-Bounty-Research-Notes/actions/runs/46494550812) |
| Application-Security-Playbooks | [46494559512](https://github.com/Chetan-Biranje/Application-Security-Playbooks/actions/runs/46494559512) |

## Preliminary security review
- Enumerated all 15 default branch file trees; the responses were not truncated. 93 file entries were returned before adding this report. No obvious .env or private-key file path appeared.
- Retrieved each of the 14 subject docs/RESEARCH.md files. A limited regex screen for private-key markers, GitHub tokens, AWS access keys, Slack tokens, credential-bearing database URIs and common API key prefixes returned zero matches. This screen does not cover all credential formats, all files or Git history.
- Prior offline test report documents 41/41 passed tests on 14 SHA-matched synthetic lab files. The current hosted workflow success confirms the CI job succeeded at the observed revisions, not that the toy labs validate real-world vulnerabilities.
- Remaining: comprehensive secret scanning of all reachable Git history, full code/configuration and licensing review, immutable workflow dependency pins, GitHub Pages activation/verification, reviewed prerelease publication, original artifact recovery. Do not label this a full security audit or production certification.

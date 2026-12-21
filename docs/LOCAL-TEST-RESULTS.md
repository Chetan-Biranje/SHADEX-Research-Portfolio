# Offline lab verification — 2026-12-01 IST

Python 3.13.5; unittest discovery; 14 suites, 41 test methods passed, zero failures. Each retrieved GitHub lab source was transcribed into an isolated temporary directory; calculated Git blob SHA matched the connector-reported SHA for all 14 before reporting results. Every subprocess exited zero.

| Repository | Tests passed | Git blob SHA |
|---|---:|---|
| [API-Authorization-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/blob/main/research/API-Authorization-Research/labs/test_synthetic_lab.py) | 5 | `17c39d6c965e14c88db3186c65472cb67ad327d4` |
| [Web-Application-Security-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/blob/main/research/Web-Application-Security-Research/labs/test_synthetic_lab.py) | 3 | `3f804e5af4671bb444ab707a5c0a22c7513b6c8a` |
| [Business-Logic-Security-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/blob/main/research/Business-Logic-Security-Research/labs/test_synthetic_lab.py) | 2 | `d225b8602b44a076d1b2e3cc6dc6fe052865bc64` |
| [OAuth-OIDC-Security-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/blob/main/research/OAuth-OIDC-Security-Research/labs/test_synthetic_lab.py) | 3 | `dff269eefac7ab60fe4e517f5a1981851123a1fb` |
| [OWASP-Security-Labs](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/blob/main/research/OWASP-Security-Labs/labs/test_synthetic_lab.py) | 3 | `27503e410dc7f510960090879366c15e0705d3fa` |
| [DevSecOps-Security-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/blob/main/research/DevSecOps-Security-Research/labs/test_synthetic_lab.py) | 3 | `4cff8e71090d357de2ee9c1c68397cfa50059918` |
| [Threat-Modeling-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/blob/main/research/Threat-Modeling-Research/labs/test_synthetic_lab.py) | 2 | `fbf7446fcfb63acfa3107689c2afbf1f1589e427` |
| [Digital-Forensics-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/blob/main/research/Digital-Forensics-Research/labs/test_synthetic_lab.py) | 2 | `95add28f262b47f056de021080d15eba3de5dfa0` |
| [Linux-Security-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/blob/main/research/Linux-Security-Research/labs/test_synthetic_lab.py) | 2 | `a4c8f1092faa4047c7acce20e31510a6315ce3df` |
| [Secure-Coding-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/blob/main/research/Secure-Coding-Research/labs/test_synthetic_lab.py) | 4 | `426d656ad4aac03c39a01f22047765d9493442f3` |
| [Python-Security-Utilities](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/blob/main/research/Python-Security-Utilities/labs/test_synthetic_lab.py) | 3 | `ee408a8c9931ea2a5e24f03ed71378c12fd9da86` |
| [Security-Recon-Research](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/blob/main/research/Security-Recon-Research/labs/test_synthetic_lab.py) | 3 | `09a9575cde6f467bd2103184f1eca7c2bb449f27` |
| [Bug-Bounty-Research-Notes](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/blob/main/research/Bug-Bounty-Research-Notes/labs/test_synthetic_lab.py) | 3 | `3a5da025132d97f98a3eafb30bd5c6c9049926f7` |
| [Application-Security-Playbooks](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio/blob/main/research/Application-Security-Playbooks/labs/test_synthetic_lab.py) | 3 | `7d41f46b070a80e6fed1d0c766ba0e1192fe5704` |

Reproduce with `python -m unittest discover -s labs -p "test_*.py" -v` in each repository. These are newly authored synthetic examples, not proof of historical research achievements or real-service vulnerabilities. Hosted GitHub Actions results, original source recovery, full security review and history secret scanning remain unverified.

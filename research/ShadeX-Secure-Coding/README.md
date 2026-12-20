# ShadeX | Privacy-aware logging

A Python example of privacy-aware logging with an allowlist and unit tests.

[![Project checks](https://github.com/Chetan-Biranje/ShadeX-Secure-Coding/actions/workflows/checks.yml/badge.svg)](https://github.com/Chetan-Biranje/ShadeX-Secure-Coding/actions/workflows/checks.yml)

## Quick start

Run `python3 -m unittest -v` locally. The three tests check unexpected fields, missing fields and unrecognized values.

Run `python -m unittest -v` in this folder with Python 3.10 or newer. No third-party dependencies are required.

The example builds a new record containing only an approved event name and outcome. It never copies the original payload. Unknown values are replaced with fixed labels. This narrow example does not handle log storage, access controls or retention.

## Verification and related work

Run `python3 verify.py` to check required documentation and flag direct private report links. These checks cannot establish whether a report is accurate.

[Related project](https://github.com/Chetan-Biranje/ShadeX-Bug-Bounty-Tracker) · [Research articles](https://chetanbiranje.medium.com/) · [Portfolio](https://chetanbiranje.tech/)

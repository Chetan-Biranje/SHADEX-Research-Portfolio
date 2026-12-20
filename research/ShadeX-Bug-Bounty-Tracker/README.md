# ShadeX | Offline report tracker

An offline report dashboard with fictional records and separate draft counts.

[![Project checks](https://github.com/Chetan-Biranje/ShadeX-Bug-Bounty-Tracker/actions/workflows/checks.yml/badge.svg)](https://github.com/Chetan-Biranje/ShadeX-Bug-Bounty-Tracker/actions/workflows/checks.yml)

## Quick start

Open `index.html` in a browser. Use `node tracker.test.cjs` to verify the displayed totals for four filters.

Open index.html locally. All five examples are fictional. No login or network service is required. The demo does not sync or save changes.

Select Draft to see one row and zero submitted reports. Select Informational to see zero paid. All should restore five rows, four submissions and $0.

## Verification and related work

Run `python3 verify.py` to check required documentation and flag direct private report links. These checks cannot establish whether a report is accurate.

[Related project](https://github.com/Chetan-Biranje/ShadeX-Bug-Report-Templates) · [Research articles](https://chetanbiranje.medium.com/) · [Portfolio](https://chetanbiranje.tech/)

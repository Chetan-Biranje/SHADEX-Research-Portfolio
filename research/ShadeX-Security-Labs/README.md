# ShadeX | Evidence review lab

Practice distinguishing evidence from assumptions in a fictional calendar privacy review.

[![Project checks](https://github.com/Chetan-Biranje/ShadeX-Security-Labs/actions/workflows/checks.yml/badge.svg)](https://github.com/Chetan-Biranje/ShadeX-Security-Labs/actions/workflows/checks.yml)

## Quick start

Read the scenario and draft a one-sentence title before opening the worked review. Score your draft against the three criteria below.

A fictional calendar shows a cancelled event on a cached screen. The confirmation email says the cancellation succeeded. No other records are available.

## Exercise

Write a title, one observation and one limitation. Decide whether the evidence proves that another person accessed the event. Compare your answer with the review below.

## Worked review

- Title — Cancelled event remains visible on a cached calendar screen.
- Observation — The email and screen show different states.
- Limitation — Neither record establishes the current server state or what another user can see.
- Decision — Keep as a display consistency note. No privacy impact has been established.

Give yourself one point each for a precise title, a directly supported observation and an explicit limitation.

## Verification and related work

Run `python3 verify.py` to check required documentation and flag direct private report links. These checks cannot establish whether a report is accurate.

[Related project](https://github.com/Chetan-Biranje/ShadeX-Cybersecurity-Roadmap) · [Research articles](https://chetanbiranje.medium.com/) · [Portfolio](https://chetanbiranje.tech/)

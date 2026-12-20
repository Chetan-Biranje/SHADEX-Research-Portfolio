<p align="center">
  <a href="https://github.com/Chetan-Biranje"><img src="https://raw.githubusercontent.com/Chetan-Biranje/Chetan-Biranje/5111ad7a69727a059cb723284364beec35255274/assets/shadex-command-center.svg" width="760" alt="ShadeX at a neon-blue cybersecurity command center"></a>
</p>
<p align="center">
  <a href="https://github.com/Chetan-Biranje">Researcher profile</a> ·
  <a href="https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio">Research portfolio</a> ·
  <a href="https://chetanbiranje.medium.com/">Research notes</a>
</p>

# Bug Bounty Report Templates

A report template and three checklists for HackerOne and Bugcrowd style submissions. They are general and contain no real program details.

Part of the [SHADEX Research Portfolio](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio).

## Contents

- [templates/report.md](templates/report.md): a short report structure
- [checklists/impact-before-submit.md](checklists/impact-before-submit.md): prove impact before you write
- [checklists/informational-closure.md](checklists/informational-closure.md): findings that are often closed as informational, and what would change that
- [checklists/duplicates-and-scope.md](checklists/duplicates-and-scope.md): scope and duplicate checks

## How to use

1. Read the program policy and scope.
2. Go through the impact checklist while you still have the test setup open.
3. Fill in the report template. Keep it short.
4. Run the duplicate and scope checklist, then submit.

These are working notes, not guarantees. Triage rules differ by program and platform.

## Source and example checklist

Use this checklist alongside [How to use](#how-to-use).

- [ ] Open each source link and check that the cited passage supports the claim for the stated version. Record the title and date checked.
- [ ] Label invented inputs and expected outputs as synthetic. For example, `example.org` in a sample report is a placeholder. Remove private identifiers and credentials.
- [ ] Mark a result as confirmed only when a reviewer can reproduce it from the recorded steps, environment and observed output. Otherwise label it unverified.

## First contribution

Read the [contribution guide](CONTRIBUTING.md) and start with [this documentation issue](https://github.com/Chetan-Biranje/Bug-Bounty-Report-Templates/issues/1). See [LICENSE](LICENSE) for Apache 2.0 and [NOTICE](NOTICE) for attribution.

## AI assistance

AI tools may assist with work in this repository. Contributors should review and verify AI-assisted changes before submitting them.

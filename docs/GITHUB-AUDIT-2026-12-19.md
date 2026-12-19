# GitHub account audit — 2026-12-19

## Scope and method

Audited the connected GitHub account `Chetan-Biranje` using repository metadata, default-branch recursive Git trees, selected project documents, recent Actions runs, and the latest ShadeX research-sync job logs.

- 44 repositories are visible to the connected account.
- All 44 repositories report `main` as their default branch.
- 35 repositories are public and 9 are private.
- Repository tree listings were inspected. This confirms which paths exist on GitHub; it does not prove that every historical local file, raw dataset, attachment, or external account export has been uploaded.
- No repository files were deleted or overwritten during this audit.
- No secrets, API keys, tokens, private vulnerability details, or personal data were copied into public repositories.

## Verified workflow evidence

- `shadex-research-sync`: latest run on 2026-12-19 14:29 UTC completed successfully. The three offline self-test suites passed and the read-only sync script ran. Earlier runs on the same day failed. Notion write mode is explicitly disabled in the workflow. A successful job does not by itself prove that every external Notion page or Tapline/Crossref check returned complete data.
- `SHADEX-Research-Portfolio`: latest observed GitHub Pages build/deployment run completed successfully on 2026-12-16.
- `Rakshika`: latest observed Security and CI runs completed successfully on 2026-12-14 and 2026-12-11 respectively.
- `Raksha-Relay`: latest observed workflow validation run completed successfully on 2026-12-10; earlier validation attempts failed.
- `ShadeX-Security-Research`: latest observed project checks run completed successfully on 2026-12-12.
- `ShadeX-Release-Ledger`: no Actions runs were returned in the inspected recent-runs query.

## Confirmed project gaps

### Research portfolio

The existing `docs/PENDING_TASKS.md` still lists research reconciliation, topic/methodology organization, portfolio-link and claim validation, and licensing/accessibility review as open.

The existing `docs/RECOVERY-INVENTORY.md` explicitly says original file recovery is not established. It identifies historical source material as missing for several projects, including API authorization, DevSecOps, digital forensics, and security reconnaissance. Recovery must come from owned backups or explicitly authorized accounts; do not fabricate source artifacts or publish private vulnerability material.

### Rakshika

The existing `docs/PENDING_TASKS.md` still lists production-host/TLS/monitoring/rollback/backup confirmation, independent security and recovery sign-off, representative cross-tenant workflow validation, provider settlement checks, worker/event recovery validation, and signed package verification as pending.

### ShadeX Release Ledger

The existing `docs/STATUS.md` reports 17 local unit tests and synthetic example execution as passing, but lists independent security review, CI configuration/execution, broader platform tests, bounded-load performance, provenance/signature strategy, and clean-copy recovery as pending. Synthetic examples are not production evidence.

### ERPNext

The repository contains local, preview, and production Compose definitions plus backup and smoke-operation assets. Repository presence alone does not prove that a live deployment, HTTPS endpoint, scheduled backup, or restore has been tested.

## Follow-up actions required to complete data migration

1. Compare the contents of owned local working folders and authorized backup archives against the GitHub repository trees.
2. Recover missing original artifacts only when their source and permission can be verified.
3. Record each recovered artifact's source path, source commit (if known), SHA-256, recovery date, and license/permission status.
4. Keep private reports, personal records, credentials, customer data, and unreleased sensitive findings in appropriately private storage.
5. Run and inspect the relevant CI workflows; retain run links and test evidence.
6. Update each project's pending-task register only when a merged change, reproducible test, or approved decision supports closure.

## Audit conclusion

GitHub contains substantial project structure and code, but this audit cannot certify that all ShadeX research data and historical source files have been uploaded. The recovery inventory confirms that some original source material is still missing or unverified. The next required input is an inventory of the user's local project folders and authorized backup locations. No claim of complete migration should be made until that comparison is complete.

# Research publication gate

This checklist is a planned review procedure, not a completed audit.

- Confirm ownership and authorization to publish source and supporting evidence.
- Record origin, date, version, relevant commit and AI assistance; preserve original files separately.
- Distinguish new synthetic examples, historical notes, unverified hypotheses and reproduced findings.
- Review repository contents and Git history for credentials, personal data, private endpoints and confidential reports. Rotate compromised credentials; merely deleting a file does not remove history.
- Check dependency licenses and obtain authorization before applying a license to recovered material.
- Run local unit tests, review CI results, document test failures and limitations.
- Confirm external disclosures are explicitly permitted; keep private reports out of public GitHub.
- Review diagram accuracy, references and reproducibility before creating a tagged release.
- Record reviewer, date, reviewed commit and any open issues. No automatic publication of new vulnerability evidence.

## Release criteria
Release only the reviewed revision. Record exact test counts, evidence provenance and any unresolved risks. A passing synthetic test is not evidence of a vulnerability in a real service.

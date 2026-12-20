# Prove impact before you submit

Go through this list before writing the report.

- [ ] I can state in one sentence what an attacker gets.
- [ ] I showed that result with my own accounts, not only a configuration or a header.
- [ ] I know which condition is needed (logged in, victim action, specific role).
- [ ] The behaviour is reproducible from a clean session.
- [ ] I compared the vulnerable response with the correct response (for example owner and non-owner).
- [ ] I did not access, change or store data of real users.
- [ ] I stopped as soon as the issue was shown.

## Examples of "observation" versus "finding"

| Observation | What is still missing for a finding |
|---|---|
| A login page loads with an unregistered `redirect_uri` | Proof that the authorization code reaches another origin |
| `Access-Control-Allow-Origin` reflects my origin | Credentials allowed, and a sensitive response readable from my origin |
| A discovery document lists the `none` algorithm | Proof that the server accepts a token signed with it |
| A staging host name appears in a header | Something reachable and in scope that exposes data |
| A client-side limit on a number | Proof that the server accepts values outside the limit and what that causes |

If you cannot fill the right column, keep testing or keep the note in a private log.

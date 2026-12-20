# Findings that are often closed as informational

Programs differ, so check the policy. These types are commonly closed without a bounty when no impact is shown.

| Finding | What usually changes the outcome |
|---|---|
| Missing security headers | A concrete attack that the missing header enables on this app |
| CORS reflection | Credentials allowed and a sensitive response readable cross-origin |
| Open redirect on its own | A chain, for example into token theft, shown end to end |
| Missing rate limit | Abuse that causes real harm, such as account takeover by guessing |
| Version or banner disclosure | A known, exploitable flaw for that exact version, shown on the asset |
| Self-XSS | A way to make another user trigger it |
| Clickjacking on a page with no sensitive action | A sensitive one-click action on that page |
| Staging or internal host name exposed | Access to that host that exposes data, and the host in scope |

## Rule of thumb

Describe what an attacker gets, not what a scanner shows. If you cannot, expect "informational".

## Reading a closure

An informational result does not always mean you were wrong. It often means the impact was not shown. Reread the triager reply, then decide whether more testing could show impact or whether to move on.

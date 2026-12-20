# Report template

## Title

`[Bug type] in [feature] allows [impact]`

Example: `Missing ownership check in order lookup allows reading other users' orders`

## Summary

Two sentences. What is wrong, and what an attacker gets.

## Affected asset

The in-scope asset, endpoint or feature, as named in the program scope.

## Steps to reproduce

1. Set up: which accounts you used (your own test accounts only).
2. The exact request or action, with the parameter that matters.
3. The response or result you observed.
4. What a correct system would have done instead.

Keep each step short enough to follow without guessing.

## Impact

One paragraph. What data or action is exposed, who is affected, and what conditions are needed. Do not claim more than you showed.

## Proof

Screenshots, a short video or request and response pairs. Remove tokens, cookies and any real user data.

## Suggested fix

One or two lines, for example "check that the object belongs to the caller before returning it".

## Notes

Anything you did not test, and why.

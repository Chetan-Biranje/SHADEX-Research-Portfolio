"""Validate the public project guide on each change."""
from pathlib import Path

guide = Path("README.md").read_text(encoding="utf-8")
for section in ["Authorization and scope","Evidence register","limitations"]:
    if section not in guide:
        raise SystemExit("Missing expected content: " + section)
if "bugcrowd.com/submissions/" in guide:
    raise SystemExit("Private report link found")
print("README checks passed")

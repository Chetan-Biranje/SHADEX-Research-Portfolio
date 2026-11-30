# Advanced research labs

Five additional offline policy examples are available in the existing research repositories. All five new hosted regression runs completed successfully. There are 19 new test methods in the source files; these supplement 41 previously verified local tests. These examples are not real device/cloud scans or vulnerability discoveries.

| Domain | Source | New test methods | Hosted CI |
|---|---|---:|---|
| Supply chain | [Lab](https://github.com/Chetan-Biranje/DevSecOps-Security-Research/blob/main/labs/test_supply_chain_policy.py) | 4 | [Success](https://github.com/Chetan-Biranje/DevSecOps-Security-Research/actions/runs/46499776083) |
| Container | [Lab](https://github.com/Chetan-Biranje/Linux-Security-Research/blob/main/labs/test_container_policy.py) | 3 | [Success](https://github.com/Chetan-Biranje/Linux-Security-Research/actions/runs/46499783269) |
| Cloud IAM | [Lab](https://github.com/Chetan-Biranje/Threat-Modeling-Research/blob/main/labs/test_cloud_access_policy.py) | 4 | [Success](https://github.com/Chetan-Biranje/Threat-Modeling-Research/actions/runs/46499789267) |
| Android storage | [Lab](https://github.com/Chetan-Biranje/Secure-Coding-Research/blob/main/labs/test_mobile_storage_policy.py) | 4 | [Success](https://github.com/Chetan-Biranje/Secure-Coding-Research/actions/runs/46499796187) |
| AI tool authorization | [Lab](https://github.com/Chetan-Biranje/Application-Security-Playbooks/blob/main/labs/test_ai_tool_policy.py) | 4 | [Success](https://github.com/Chetan-Biranje/Application-Security-Playbooks/actions/runs/46499801495) |

Use Python 3 and `python -m unittest discover -s labs -p "test_*.py" -v` in each repository. Review the source policy assumptions before adapting to real environments.

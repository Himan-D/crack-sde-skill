# Contributing to crack-sde-skill

Contributions that make interview prep sharper, more accurate, or compatible with more AI agents are welcome!

## High-Impact Contributions
- **New Company Loop Profiles** in `references/company-loops.md`
- **Additional Domain Drills or Trade-off Tables** in `references/domains/`
- **New Swarm Topologies** in `references/swarm-orchestration.md`
- **Agent Installer Targets** in `scripts/install.sh`

## Validation Before Opening a PR
Run the local validation suite (matches GitHub Actions CI):
```bash
bash -n scripts/install.sh
python3 scripts/prep.py stats
python3 scripts/prep.py pick --domain "System Design" --priority P0 -n 3
python3 scripts/prep.py plan --role backend --days 7 --out /tmp/plan.md
```
Keep `SKILL.md` concise (< 150 lines ideal, < 500 hard cap) so it loads cleanly into any agent's context window.

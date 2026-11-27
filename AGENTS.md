# Instructions for agents

This repository is a library of standard steel sections for SolidCraft's Frame Member, each
built from dimensions read from a cited source and checked against the source's published figures.

Before adding, correcting or checking anything, read and follow
[.agents/skills/weldment-profiles/SKILL.md](.agents/skills/weldment-profiles/SKILL.md).

The rule that matters most: every dimension comes from a source listed in SOURCES.md, never from
memory or defaults, and a failing check is fixed by re-reading the source, never by changing a
published figure.

Before pushing:

```bash
python3 check/test_check_profiles.py
python3 check/check_profiles.py
python3 tools/readme_list.py --check
```

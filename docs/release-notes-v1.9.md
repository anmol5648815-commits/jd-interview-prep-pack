# v1.9: production-ready release

First public release of **jd-interview-prep-pack**: an Agent Skill that turns a job description and a CV into a 24-hour interview prep pack (DOCX/PDF, or Markdown when files can't be made).

## Install

- **Claude.ai:** download `jd-interview-prep-pack.zip` below and upload it under Plugins (older layout: Customize › Skills). Needs code execution turned on.
- **Claude Code:** copy the `jd-interview-prep-pack/` folder into `~/.claude/skills/`.
- **Any other LLM:** paste `SKILL.md` into a chat with your JD and CV.

## What's new in v1.9

- Edge-case rules: non-English JDs, JDs with no lists, very short or fresher CVs, intern vs senior question mix, eligibility-only postings.
- Clear Markdown output mode for chat apps that can't run code.
- Description shortened to 187 characters to fit Claude.ai's upload limit; `license` and `metadata.version` added to the frontmatter.
- Fix: the helper script rounded 52.5 down to 52; scores now round half up.
- Three fictional test runs (tech, non-tech, fresher) with pass/fail per check, and `tests/verify_examples.py` to re-run the checks.
- MIT license, contributing guide, issue templates, new README.

Full history: [CHANGELOG.md](https://github.com/anmol5648815-commits/jd-interview-prep-pack/blob/main/CHANGELOG.md)

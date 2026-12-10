# Contributing

Thanks for helping. This project is one Markdown file (`jd-interview-prep-pack/SKILL.md`) plus an optional helper script, so most contributions are **rule changes backed by a test run**.

## Ground rules

- **No real personal data, ever.** Don't commit or attach real CVs, real packs, names, phone numbers, emails or addresses. Use fictional people and companies (and `example.com` emails, `555`/`07700 900xxx` style phone numbers) like the files in `examples/`.
- **Never relax the honesty rules.** Changes that make the skill invent, upgrade or guess CV facts won't be merged.
- **Show the failure.** A rule change should come with the JD line or CV line that broke the old rule and what the pack did wrong.

## Ways to help

1. **Share a result:** open a ["Share your result" issue](https://github.com/anmol5648815-commits/jd-interview-prep-pack/issues/new?template=share-your-result.yml). Results from ChatGPT, Qwen, Gemini and Claude.ai are especially useful; those haven't been tested by the maintainer.
2. **Report a bug:** use the bug template and quote the exact pack line plus the CV/JD line it should have come from (anonymised).
3. **Fix a rule:** edit `SKILL.md`, add an entry to `CHANGELOG.md` (problem → fix, as in earlier versions), and bump `metadata.version` if the output changes.
4. **Add a test case:** add `examples/NN-short-name/` with `input-jd.md`, `input-cv.md` (fictional, with a `<!-- home: City -->` line after the first comment), the `content.json` a run produced, and the built DOCX/PDF. Then run the checks.

## Running the checks

```bash
pip install python-docx reportlab pypdf
# build a pack from a content file
python jd-interview-prep-pack/scripts/build_pack.py examples/01-tech-backend-engineer/content.json --out examples/01-tech-backend-engineer
# check every example
python tests/verify_examples.py
```

`verify_examples.py` checks the seven sections, the score formula, counts, CV sources, gap plan coverage, contact-detail leaks and that every number in a claim appears in the CV or JD. It can't judge whether a verb was upgraded: re-read each answer against its CV line yourself.

## Building the release ZIP

From an up-to-date `main`, with the skill folder at the root of the archive:

```bash
git archive --format=zip -o dist/jd-interview-prep-pack.zip main jd-interview-prep-pack/
```

Attach `dist/jd-interview-prep-pack.zip` to the GitHub release (`dist/` is git-ignored).

## Style for SKILL.md

- Numbered steps, short sentences, one rule per bullet, and an example or a default for every rule.
- Keep `SKILL.md` self-contained and under about 5,000 tokens, so it still works when pasted into any chat.
- Keep the `description` under 200 characters (Claude.ai's upload limit).

## Pull requests

One topic per PR. Fill in the PR template. Maintainers may ask for a test run that shows the change.

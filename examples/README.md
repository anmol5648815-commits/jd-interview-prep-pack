# Test runs (v1.9)

Three runs of `SKILL.md` v1.9 on three different JD + CV pairs. **Every JD, CV, person and company here is fictional**, written for testing. The CVs deliberately include an email, a phone number, a profile URL and a home city, to test that the skill strips them.

| Case | Role | Candidate profile | What it tests | Score | Pages |
|---|---|---|---|---|---|
| [01-tech-backend-engineer](01-tech-backend-engineer/) | Backend Engineer (Python) | Mid-level, about 5 years | Tech role, live coding and system design stages, 70/30 formula | 56 / 100 | 13 |
| [02-non-tech-assistant-store-manager](02-non-tech-assistant-store-manager/) | Assistant Store Manager | Café shift supervisor | Non-tech role, role-play selection, start date already passed, eligibility line inside a requirements list, volunteering evidence | 66 / 100 | 12 |
| [03-fresher-data-analyst-intern](03-fresher-data-analyst-intern/) | Data Analyst Intern | Final-year student, very short CV | Fresher, academic evidence, numerical test and live Excel task, availability clash | 53 / 100 | 12 |

Each folder has `input-jd.md`, `input-cv.md`, the `content.json` the run produced, and the finished `*-prep-pack.docx` and `*-prep-pack.pdf`.

## How the runs were done

- The packs were produced by Claude (Opus 5.5) in Claude Code, following `SKILL.md` step by step and building the files with `scripts/build_pack.py` (LibreOffice for the PDF).
- These runs were made in the same session that edited `SKILL.md`, not in a fresh session with no history. A cold run in a new chat is still worth doing (see the main README's "Try it" section).
- The automated checks are in [`tests/verify_examples.py`](../tests/verify_examples.py). Run `python tests/verify_examples.py` from the repo root. Its full output is in [`verify-output.txt`](verify-output.txt).

## Results: pass/fail per check

| Check | 01 tech | 02 non-tech | 03 fresher |
|---|---|---|---|
| DOCX and PDF built | PASS | PASS | PASS |
| All 7 sections present, in order | PASS | PASS | PASS |
| Score matches the formula (recomputed independently) | PASS (55.56 → 56) | PASS (66.25 → 66) | PASS (52.50 → 53) |
| 3 selling points, 3 gaps, 5 questions to ask | PASS | PASS | PASS |
| 13 to 17 questions across Technical / Role-specific / Behavioural | PASS (15) | PASS (15) | PASS (15) |
| Every answer names a CV source | PASS | PASS | PASS |
| STAR answers have all four parts | PASS (7) | PASS (6) | PASS (5) |
| Every Partial/Missing row has a gap plan row | PASS (7) | PASS (5) | PASS (7) |
| No contact details or home city in the PDF | PASS | PASS (after fix, see below) | PASS |
| Every number in a claim appears in the CV or JD | PASS | PASS (after fix) | PASS |
| Schedule runs Hour 0 to Hour 24 and ends with the checklist | PASS | PASS | PASS |
| Manual: no verb or scope stronger than the CV line ("restate, never upgrade") | PASS (after fix) | PASS (after fix) | PASS (after fix) |

## What failed on the first pass, and what changed

These are real failures from the first build, kept here on purpose.

| Found | Where | Fix |
|---|---|---|
| The candidate's home city appeared as part of a CV fact ("Leeds Scouts"), which hard rule 6 forbids. | 02 | Pack corrected. SKILL.md now also says places named in the JD itself (the job's location) are fine, which was an unstated ambiguity: the store in this JD is in the same city. |
| "About 2.5 years" was computed from dates instead of using the CV's own wording ("two and a half years"). | 02 | Pack uses the CV's words. |
| Five answer lines said more than the CV: "pagination is everyday work", "which made changes risky", "where mistakes cost customers money", "new baristas join regularly", "which my degree doesn't teach". Found by re-reading each answer against its CV line. | 01, 02, 03 | Cut back to the CV's words or turned into a bracketed prompt for the candidate. |
| **Script bug:** `build_pack.py` used Python's `round()`, which rounds 52.5 down to 52 (banker's rounding). Case 03 lands exactly on 52.5. | script | Now rounds half up (53). SKILL.md states ".5 rounds up". |
| The number checker flagged "p95" (latency percentile, general knowledge) and the hypothetical "8 people" taken from the question itself. | checker | Checker now ignores numbers glued to letters and numbers that appear in the question being answered. |

## Edge cases these runs cover

- **Fresher / very short CV (03):** coursework, a dissertation and a society treasurer role used as evidence and rated by the normal rules; the dissertation is Strong only because the JD line accepts academic projects.
- **Eligibility-only lines (02, 03):** "Flexible availability" sits inside the requirements list but is moved to Eligibility checks and not scored. The intern's February start vs a June graduation is raised as a risk, not guessed away.
- **Dates (02):** the advertised start date had already passed on the run date and is flagged.
- **Seniority (01 vs 03):** the mid-level pack prepares live coding and system design; the intern pack prepares a numerical test and a live Excel task.

Not covered by these three runs: a non-English JD, a JD with no bulleted lists, and a missing CV. SKILL.md has rules for each (see "Edge cases"), but they were not exercised here.

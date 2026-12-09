# Changelog

Changes to `SKILL.md` (and the helper script) made after the first draft. Every entry comes from a test run or a review that found a problem. Newest version at the bottom.

## v1.1: before testing (reviewer feedback at Checkpoint 2)

- **SKILL.md now works on its own.** The build section no longer depends on the bundled script or the example files. Writing the DOCX directly with python-docx is the default, with a full layout spec (page 1 score box, section page breaks, table widths and colours, question layout, tick boxes). The script is an optional shortcut, and Markdown is the last resort if no code can run.
- **Example pack anonymised further.** City and state names in `examples/` replaced with `[City]` and `[State]`.

## v1.2: after test 1 (JD 2: Begun, AI Engineer expert panel)

What went wrong in the run, and the fix made in `SKILL.md`:

| Problem in the JD 2 run | Fix in SKILL.md |
|---|---|
| The JD had no "preferred" section, so one loosely optional line was tagged Preferred and carried 30% of the score (65/100). | Tag Preferred only when the JD marks it optional. With fewer than 2 Preferred rows, every row is scored equally: `100 × points ÷ rows`. The helper script uses the same rule. |
| The core question ("which model do you trust for which job") is about opinions, which no CV holds. That clashed with "use brackets sparingly". | Hard rule 3 now allows opinion/preference questions as the exception: give the answer a structure, put the opinion in brackets, anchor it to the nearest CV fact, add a Flag. |
| The first selection stage was an AI voice interviewer, so "questions to ask the interviewer" had no one to ask. | If the first stage has no human, keep the 5 questions and label them for the first human contact. The schedule now ends with a timed mock of the real selection format. |
| The JD's start date had already passed; the skill didn't say to check dates. | New analysis step: compare JD dates with today; passed dates go to Eligibility checks. |
| Snapshot overflowed page 1, and the score reason was repeated. | Snapshot must fit page 1 with the score box; items one or two lines; the reason appears only in the box. |
| LibreOffice was installed but not on the PATH; the skill would have skipped it. | Check LibreOffice's default install folder before falling back to docx2pdf/reportlab. |
| Small guesses: eligibility as a list or a table; whether free resource links count as "profile links"; where to save. | Eligibility is a table; only the candidate's own links/handles are banned; save to the folder the user names. |

## v1.3: after test 2 (JD 3: Synthires, Social and Community Lead)

| Problem in the JD 3 run | Fix in SKILL.md |
|---|---|
| Preferred lines that repeated Must lines (complaints/moderation, influencer work) were scored twice, and the same evidence got different ratings (influencer work: Partial as Must, Missing as Preferred). That dragged the score to 58. | A Preferred line that repeats a Must line is merged into the Must row and scored once. The same evidence gets the same rating everywhere. |
| No rule for rating the candidate's own channels or personal projects, or results shown without a method. | Own projects count as evidence: Strong when scale and setting are comparable to the JD, Partial when smaller, personal, or results without method. |
| The helper script hard-coded "5 questions to ask the interviewer", so the AI-interview rule from v1.2 forced a hand edit of the DOCX. | Script now accepts `questions_heading` / `questions_note`. SKILL.md says its own rules win over the script, and to convert to PDF only after the last edit. The exact-match rule for gap plan rows is now written in SKILL.md, not only in the script's error message. |
| The tester listed eligibility items the JD only loosely implied. | Eligibility lists only what the JD states or directly implies; if none, one row saying so. |
| Unclear whether a region named in a CV fact breaks the "no address" rule. | Home city is banned; place names that are part of a CV fact are allowed. |
| Schedule order was ambiguous ("gaps first" vs "selection format first"); sleep was unspecified. | Fixed order: eligibility, gaps and revision, answers out loud, 7 to 8 hours of sleep ending 5 to 6 hours before the interview, then a timed mock of the real format, then the final review. |
| Unclear when to add a Flag line. | Flag whenever an answer rests only on an adjacent example or a bracketed fill-in. |

## v1.4: score stability (re-runs of JD 2 and JD 3 on v1.3)

Re-running JD 3 three times gave scores of 58, 65 and 50 for the same JD and CV. The cause was how each run split, merged and tagged requirement rows, not the evidence. JD 2's re-run also split one "relevant profiles include A, B, C" line into three Preferred rows, which moved it from the "all rows equal" formula to the 70/30 formula.

| Problem | Fix in SKILL.md |
|---|---|
| Different runs built different requirement rows from the same JD. | One row per JD line, in the JD's order. Never split a line; never add rows the JD doesn't list. A requirement repeated across sections keeps its first row, noted "(also listed under …)". |
| A list of alternatives ("one or more of", "relevant profiles include") became several rows. | One row, rated on the candidate's best match. Rows may never be split or merged to change which formula applies. |
| "Partial = related or transferable" was too loose; runs disagreed on, for example, sales experience vs creator-rate negotiation. | Partial = the same kind of activity in a different setting or at smaller scale. Missing includes "only loosely related". A business the candidate owns counts as a brand. |
| Home city appeared as a job location in a CV fact. | Place names in CV facts are allowed unless the place is the home city. |
| Schedule times like "13:00 to 21:00" read as clock times; no mock format for AI interviews. | Times are labelled "Hour 3 to Hour 5". AI or one-way video interview mock: 8 questions, aloud to camera, about 2 minutes each, recorded and reviewed. |
| Script eligibility note always said "before the assessment"; SKILL.md didn't mention the gap plan `item` field; page 1 asked for "small caps" the script doesn't produce. | Note now says "before you apply or interview"; `item` documented; page 1 spec says bold grey uppercase. |
| The TELUS reference example didn't follow the new row rules. | Example rebuilt with one row per JD line (still 79/100). |

## v1.5: deterministic rows and ratings (stability runs on v1.4)

Testing note: inside the authoring session, the Skill tool kept serving an older cached copy of SKILL.md, so two v1.4 "stability" runs actually ran v1.3. Later runs read the installed file from disk. A new Claude Code session loads the current file.

On v1.4, two runs of JD 3 built nearly the same rows (22 vs 23) but scored 57 vs 50. Two judgement calls caused the gap:

| Problem | Fix in SKILL.md |
|---|---|
| "Same requirement" and "repeats" had no test, so runs merged different overlapping lines. | No merging at all: one row per JD line, overlapping lines stay separate ("if the JD says something twice, it matters twice"). Only a word-for-word duplicate is dropped. |
| The candidate's own channels and business were rated Strong in one run and Partial in another (5 rows flipped). | Evidence only from own channels, own business or personal projects is always Partial, unless the JD line accepts self-directed work. Strong needs a job, contract, client engagement or formal qualification. |
| "And" lines (create *and* evaluate) with only one part evidenced were rated Strong. | Every part of an "and" line needs evidence for Strong; otherwise Partial. |
| Sub-bulleted alternatives under "one or more of the following:" could read as several lines. | Lead-in plus its sub-bullets is one row. |
| No rule when the JD has no dates. | Eligibility always has a "Dates" row. |
| The reference example used clock-style times and an unexplained [State]. | Example rebuilt under the new rules (78/100): hour labels, Dates row, own-channel creativity rated Partial; SKILL.md notes the placeholders are for publication only. |

## v1.6: final fixes (final runs of JD 2 and JD 3 on v1.5)

JD 3 was run twice more on v1.5. Both runs built the identical 23 rows. Scores were 46 and 41; the 5-point gap comes from three borderline Partial/Missing calls (sales negotiation vs creator-rate negotiation; being selected as a creator vs managing creators). That is down from a 15-point spread before v1.4, and is accepted as the remaining margin of judgement.

| Problem | Fix in SKILL.md |
|---|---|
| JD 2 lists the same three requirements twice ("Qualifications", then "Key Requirements", reworded), so each was scored twice. | If a whole list is restated under another heading (same items, same order, reworded), use the first list only. |
| JD 2 has no bulleted duties, so the run built rows from prose sentences, which also changed which formula applied. | Rows come only from listed lines. Prose about the role feeds the questions, revision notes and company angle. |
| Mock for AI interviews assumed a camera; JD 2's is voice only. Schedule said "in the evening" but uses hour labels. | Record on camera for video, audio only for voice; "the block before sleep" instead of "evening". |
| 21 gap-plan rows each needed their own "tonight" task, which can't fit in 24 hours. | Rows sharing a gap point to one shared task ("Covered by the task for …"). |
| The home state appeared in a CV fact; the rule only covered the home city. | Home city or home region is left out. |
| The candidate's own business has 200+ paying clients; unclear if that is "own business" (Partial) or "client engagement" (Strong). | Work delivered to paying clients through the own business is client engagement; the business's own social channels are own channels. |
| Score reason ran to five printed lines. | Reason is at most 30 words. |
| Script: link check rejected any github.com link, including free learning resources; schedule note said "adjust the clock times". | Link check now targets profile sites only; note now says "Hour 0 is when you open this pack; Hour 24 is the interview." |

## v1.7: last clarifications (final JD 2 run on v1.6)

The final JD 2 run applied the restated-list rule correctly: 3 rows, 50/100, no invented facts. It raised two gaps in the rules:

| Problem | Fix in SKILL.md |
|---|---|
| Only 2 Missing/Partial rows, but the Snapshot needs exactly 3 gaps, so the run split one row to make a third. | If there are fewer than 3 weak rows, fill the rest with the biggest risks in the selection process, labelled as risks. |
| The JD has no job title, so the run invented one. | Name the role in 4 words or fewer from the JD's wording and add "(no title in the JD)". |
| "Relevant profiles include" in a prose paragraph conflicted with "prose doesn't become rows". | That phrase marks a Preferred row only when it is a listed line. |

## v1.8: restate, never upgrade (reviewer feedback after testing)

| Problem | Fix in SKILL.md |
|---|---|
| The final JD 2 pack said the candidate "compared tools across 210+ hours of live teaching"; the CV only says he *teaches* those tools. The reference example had similar upgrades ("understand how AI systems fail from the inside", "I write for a living", "you already do this job"). | New hard rule 2, **Restate, never upgrade**: selling points, match evidence and answers use the CV's own verbs and scope (teaching is not comparing, "contributed" is not "led", a list of tools is not a ranking). Each claim is checked against its CV line and cut back or marked as inference. New quality check: re-read every selling point and answer against its CV source. |
| | The JD 2 test pack and the TELUS example were corrected and rebuilt (scores unchanged: 50 and 78). |

## v1.9.1: portability test fix

The published SKILL.md was given to two fresh, no-history agents (one on a smaller model) with the README example input. Both followed it without stalling, inventing CV facts or leaking contact details. One rule was still read two ways:

| Problem | Fix |
|---|---|
| "Covering every part of the line" was read differently for a line that lists criteria ("quality, relevance, accuracy and usefulness"): one run rated it Strong, the other Partial, a 7-point score gap. | "Every part" now means every action and object the line names, not every quality word in a list of criteria. |

## v1.9: production-ready release (audit and three new test runs)

Three new runs on fictional JD + CV pairs (tech, non-tech retail, fresher intern) are in `examples/`, with pass/fail per check in `examples/README.md`.

| Problem | Fix |
|---|---|
| **Script bug:** `build_pack.py` used Python's `round()`, which rounds 52.5 down to 52. The fresher test landed exactly on 52.5. | Score now rounds half up; SKILL.md says ".5 rounds up". |
| Claude.ai's skill upload limits the description to 200 characters; the old one was 616. | Description cut to 187 characters, keeping what it does and the trigger phrases ("interview prep", "prepare me for this job", "I have an interview tomorrow", "JD and CV"). Added `license: MIT` and `metadata.version`. |
| Typo "or or" in the Must/Preferred tagging rule. | Fixed. |
| No rules for a non-English JD, a JD with no lists, a very short or fresher CV, senior vs intern question mix, or a posting that is mostly eligibility lines. | New "Edge cases (defaults)" section in step 1. |
| "Exactly 3 selling points" was impossible for a very short CV. | Fewer real selling points allowed, topped up with labelled "Strength to build" items. |
| When pasted into a chat app with no code tool, the Markdown fallback was a one-line "last resort". | The build step now chooses the output first and gives an exact Markdown layout. |
| If a file can't be opened, or today's date is unknown, the skill had no default. | Ask the user to paste the text; say the date is unknown instead of guessing. |
| Test run 02 printed the candidate's home city inside a CV fact ("Leeds Scouts"), against hard rule 6. The job itself was in the same city, which the rule didn't address. | Pack fixed. Rule 6 now says places named in the JD (the job's location) are fine. |
| Re-reading answers against their CV lines found five small upgrades across the three runs (for example "pagination is everyday work"). | Fixed in the packs. The existing "restate, never upgrade" rule covered them; no rule change needed. |
| No worked example of the score formula. | Added one under step 3.4. |
| The reference example printed the author's real name. | Replaced with "Sample Candidate" and rebuilt (score unchanged: 78). PDF creation dates stripped from all example PDFs. |

Repo: MIT LICENSE, CONTRIBUTING.md, issue templates (bug, feature, share your result), PR template, `.gitignore`, `.gitattributes`, `tests/verify_examples.py`, a new README with quick start for Claude.ai, Claude Code and any other LLM, a social preview image and a launch kit in `docs/`. CHANGELOG moved to the repo root.

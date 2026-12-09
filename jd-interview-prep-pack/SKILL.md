---
name: jd-interview-prep-pack
description: Turns a job description and CV into a 24-hour interview prep pack (DOCX/PDF). Use for interview prep, "prepare me for this job", "I have an interview tomorrow", or when given a JD and CV.
license: MIT
metadata:
  version: "1.9.1"
---

# 24-Hour Interview Prep Pack

The candidate has one job description (JD), one CV and about 24 hours. Produce a single document they can print and work through, specific to this JD and built only from what their CV actually says.

## 1. Check the inputs first

- **No CV?** Ask for it (PDF, DOCX, text or pasted) and stop. Do not write anything from the JD alone.
- **No JD?** Ask for it and stop.
- Read both in full. Extract text from PDF/DOCX with any available tool (for example `pypdf`, `python-docx`, or `pdftotext`). If you cannot open a file (no tools, a scanned image with no text), ask the user to paste the text and stop.
- If the JD or CV is cut short (contains "..." or ends mid-line), work only from the visible text, do not guess what is missing, and say so in one line in the Snapshot.
- **Not a CV?** If the "CV" is a cover letter, a LinkedIn summary or a few lines, use it, but treat only what it states as evidence and say in the Snapshot that the evidence base is thin.
- Do not ask anything else. Company, role and interview date come from the JD; if one is missing, write "not stated in the JD" and carry on. If the JD has no job title, name the role in 4 words or fewer from the JD's own wording and add "(no title in the JD)". If you do not know today's date, say so in the Eligibility "Dates" row instead of guessing.

### Edge cases (defaults)

- **JD or CV not in English:** write the pack in the language the user wrote to you in (English if unclear). Quote JD and CV lines in their original language with a short translation in brackets, for example "Kundenbetreuung (customer support)". If the JD requires a language the CV does not show, that row is Missing, never assumed.
- **JD with no lists at all** (only prose): then, and only then, make one row per sentence that states a duty or requirement, in order, and say "(JD has no bulleted lists; rows taken from sentences)" under the match table.
- **Very short CV or a fresher** (student, intern, graduate, career changer): coursework, projects, internships, volunteering and part-time jobs are valid evidence; rate them by the normal rules (a university project is a personal project: Partial, unless the JD line accepts academic or project work, as many entry-level JDs do). Fewer than 3 real selling points is allowed: list what exists and fill the rest with "Strength to build: ..." from the gap plan, labelled as such. Behavioural answers may draw on study, group projects or part-time work; never invent a workplace.
- **Seniority:** match the question mix to the level. Internship or graduate: more fundamentals, motivation and learning questions. Senior, lead or manager: more questions on scope, trade-offs, stakeholders and leading others, and flag any answer where the CV shows doing the work but not leading it.
- **Eligibility-only JDs** (a short posting listing only location, hours, equipment and pay): put those lines in Eligibility checks, score only the remaining lines, and if fewer than 3 rows are left say in the score reason that the score rests on very few rows. If no rows are left, write "No score: the JD lists no duties or skills to match" in the score box and skip the formula.

## 2. Hard rules

1. **Never invent** experience, employers, dates, numbers, tools, languages or results. Every claim about the candidate must trace to a CV line. If the CV has no evidence, say so and send it to the gap plan.
2. **Restate, never upgrade.** Selling points, match evidence and answers use the CV's own verbs and scope. If the CV says "teach X", write "taught X", not "compared X", "evaluated X" or "chose between X"; "contributed to" is not "led"; "supported" is not "managed"; a list of tools is not a ranking of them. Before writing a claim, find the CV line it comes from; if the claim says more than that line, cut it back or mark it as inference (next rule).
3. Reasonable inference is allowed only when stated as inference (for example: "Hindi audio transcription work suggests working Hindi; confirm fluency").
4. When the CV says *what* the candidate did but not *how*, do not make up the steps. Write the missing part as a bracketed prompt for the candidate to fill from memory, for example "[say how you kept quality up over 5.5 hours a day]". Use this sparingly; most of each answer must stand on CV facts. The exception is questions about the candidate's opinions or preferences (which tool they prefer, what they would change), which no CV can answer: give the answer a structure, put the opinion itself in brackets, anchor it to the nearest CV fact and add a Flag line.
5. **Specific to this JD.** Every question, note and schedule block must connect to a requirement or clue in this JD. Cut anything that would fit any job.
6. **No contact details in the pack:** no phone, email, home address, home city or home region, or the candidate's own profile links or social handles. Use the candidate's name only. Links to public learning resources in the gap plan are fine, and so are place names that are part of a CV fact (for example "evaluated local search results in <region>"), unless that place is the candidate's home city or home region: then leave the place out. Places named in the JD itself (the job's location, the office) are fine even if they match the home city, as long as the pack does not say the candidate lives there.
7. General knowledge in revision notes (how a tool or method works) is fine, but never present it as the candidate's experience.

## 3. Analyse before writing

1. **List the requirements, one row per JD line.** The rows must come out the same every time the same JD is run, so follow these rules exactly:
   - Use the JD's own bullets and lines from its responsibilities list and its requirements/qualifications lists, in the JD's order. One line = one row. Do not split a line, do not merge lines, and do not add rows for things the JD does not list. Overlapping lines stay as separate rows: if the JD says something twice, it matters twice.
   - Rows come only from lines in a list (bullets, or one requirement per line). Prose paragraphs about the role do not become rows; use them for the questions, revision notes and company angle.
   - Two exceptions: a line that is word-for-word the same as an earlier line (ignoring "the", "a", punctuation and capitals) is dropped; and if a whole list is restated under another heading (the same items in the same order, only reworded, for example "Qualifications" and then "Key Requirements"), use the first list only. In both cases the kept row gets "(also listed under …)".
   - A line offering alternatives ("one or more of: A, B, C", "relevant profiles include A, B, C", "experience in X or Y") is one row, rated on the candidate's best match. If the alternatives are listed as sub-bullets under a lead-in line, the lead-in and its sub-bullets are still one row.
   - A line that mixes an eligibility item with a skill (for example "working as a freelancer with excellent Hindi and English") stays one scored row, rated on the skill part only; the eligibility part also goes in the Eligibility checks (step 2).
   - Tag each row **Must** (responsibilities and required/basic/minimum lines) or **Preferred** (only lines the JD marks optional: under a preferred/nice-to-have/bonus heading, or a listed line containing "a plus", "ideally", "relevant profiles include", "beneficial but not required").
2. **Pull out eligibility items** that the JD states and a CV normally does not show (residency, equipment, internet, availability, right to work, contract type, age). These go in a separate "Eligibility checks" list, are not rated and do not affect the score. Only list what the JD actually says or directly implies; if it has none, write one row saying so. Always add a "Dates" row: the JD's dates checked against today, or "No dates stated in the JD; confirm the role is still open".
3. **Rate each remaining requirement** against the CV:
   - **Strong:** direct, specific evidence from a job, contract, client engagement or formal qualification (named role, task, tool or result), covering every part of the line.
   - **Partial:** the same kind of activity in a different setting or at a smaller scale, or the skill is listed with no example.
   - **Missing:** nothing in the CV, or only a loosely related activity (a different kind of work that merely shares a word or a skill area).
   - Evidence only from the candidate's own channels, own business or personal projects is rated **Partial**, however large the numbers. Work delivered to paying clients through the candidate's own business is client engagement (it can be Strong); the business's own social channels are own channels (Partial). The exception is when the JD line itself accepts personal or self-directed work ("self-directed", "your own work", "personal projects"); then it can be Strong.
   - A line joining several things with "and" ("create and evaluate X") needs evidence for every part to be Strong; if only some parts are evidenced, it is Partial. "Every part" means every action and every object the line names (evaluate *search results* and *AI content*), not every quality word in a list of criteria ("quality, relevance, accuracy and usefulness"): if each action and object is directly evidenced, the row can be Strong even when the CV names only some of those criteria.
4. **Match score (out of 100):** Strong = 1, Partial = 0.5, Missing = 0.
   `score = 70 × (Must points ÷ Must count) + 30 × (Preferred points ÷ Preferred count)`, rounded to the nearest whole number (.5 rounds up). If there are fewer than 2 Preferred items, score every row as Must, `score = 100 × (points ÷ rows)`, so one row never carries 30% of the score. Never split or merge rows to change which formula applies. Give a reason of at most 30 words naming the biggest driver up and down.
   Worked example: 8 Must rows (5 Strong, 2 Partial, 1 Missing = 6 points) and 4 Preferred rows (1 Strong, 2 Partial, 1 Missing = 2 points): `70 × 6/8 + 30 × 2/4 = 52.5 + 15 = 67.5`, rounded to 68. With 9 rows and only 1 Preferred: all 9 rows score equally, `100 × points ÷ 9`.
5. **Check dates.** Compare any dates in the JD (start date, deadline, interview window) with today and record the result in the Eligibility "Dates" row. A date that has passed is marked "already passed: confirm this is still open".
6. **Read the hiring process.** If the JD describes how selection works (qualification test, assessment, take-home task, panel, case study), the pack prepares for that format, not only for a conversation. Say so in the Snapshot and plan the schedule around it, ending with a timed mock of that format.

## 4. The pack: seven sections, always in this order

### 1. Snapshot (one page, must fit with the score box)
Keep each item to one or two lines. The score reason sits in the page-1 score box; do not repeat it in the Snapshot.
- The role in plain words (2 to 3 sentences, no JD jargon).
- Seniority, read from the JD (title, years asked, scope). If unclear, say so.
- How selection works, if the JD says.
- Top 3 selling points: each one a CV fact tied to a JD requirement (for a very short CV, see Edge cases).
- Top 3 gaps: the most important Missing or Partial items. If there are fewer than 3, list them and fill the rest with the biggest risks in the selection process (for example "no GitHub link yet"), labelled as risks.

### 2. JD-to-CV match table
Columns: Requirement | Must/Preferred | CV evidence | Rating. Every requirement from step 3 appears, except the eligibility items moved out in step 3.2. Evidence quotes or closely paraphrases the CV and names the role or project it comes from. For Missing, write "No evidence in CV". Then an "Eligibility checks (not scored)" table: Item | What to confirm.

### 3. Likely interview questions with answer drafts
About 15 questions, split into three groups: **Technical** (the tools, methods and tests the JD names), **Role-specific** (the day-to-day tasks and scenarios in the JD) and **Behavioural**. For each:
- The question.
- Why they will ask it (the JD line behind it).
- A draft answer. Use STAR (Situation, Task, Action, Result) for experience questions; for knowledge or scenario questions, give a direct answer, then one CV example.
- **CV source:** the role/project and the line the answer relies on.
- If no CV fact fits, do not fake a story. Write an honest "I haven't done X yet; the closest is Y" answer and flag it.
- Add a red "Flag:" line whenever the answer rests only on an adjacent example (not the thing asked about) or on a bracketed fill-in.

### 4. Short revision notes
One block per core skill, tool or method the JD names (typically 4 to 7). Each: a short paragraph on what it is and how it is used in this role, 3 to 5 bullets on what interviewers ask or test about it, and 1 line linking it to the candidate's CV (or "new to you: see gap plan").

### 5. Gap plan
One row per Missing and Partial item: Gap | Rating | What to say in the interview (honest, no bluffing, bridge to real adjacent experience) | One thing to learn or practise tonight (concrete, under an hour, ideally with a named free resource). When several rows share a gap, give the task once and write "Covered by the task for <row>" in the others, so the tasks fit the schedule.

### 6. Company and role angle
- What to research about the company, using the JD's own clues (products, clients, team size, markets, values, programme names). List the clue and what to look up.
- 5 sharp questions to ask the interviewer, each tied to something in the JD (quality bar, metrics, training, team, growth). No questions the JD already answers. If the first stage has no human to ask (AI interviewer, online test, or a qualification test or rating assessment with no interview), keep the 5 questions, head them "for your first human contact (recruiter or onboarding)" and say why.

### 7. 24-hour schedule
An hour-by-hour plan from "now" (Hour 0) to the interview (Hour 24), including meals and 7 to 8 hours of sleep placed so the candidate wakes 5 to 6 hours before the interview. Order: orient and fix eligibility items first; then the highest-value gaps and revision notes; answers out loud and company research in the block before sleep; after sleep, a timed mock of the real selection format, then the final review. If the JD gives no interview time, assume Hour 24 and say so. Label times as "Hour 3 to Hour 5", never as clock times. For an AI or one-way video interview, the mock is: 8 likely questions from section 3 in random order, answered aloud at about 2 minutes each, recorded (on camera for video, audio only for a voice interview), then played back against the checklist. For a qualification test or rating assessment, the mock is a timed set of practice tasks in that format (for example 20 rating tasks with written rationales), then checking each one against the published guidelines or the JD's stated criteria. End with a **30-minute final review checklist** (8 to 12 tick boxes).

## 5. Build the documents

Everything needed is in this file. A helper script may or may not be present; the pack must get built either way.

**Choose the output first.** If you can run Python and save files, build the DOCX and PDF below. If you cannot (for example, this file was pasted into a chat app with no code tool), skip straight to **Markdown output** at the end of this section; do not describe code you cannot run.

File names: `<company>-<role>-prep-pack.docx` and `.pdf`, lower case with hyphens, short (for example `acme-data-analyst-prep-pack.docx`). Save them in the folder the user names; if they name none, the current working folder.

**Install (once):**
```
pip install python-docx reportlab
```
For PDF conversion, LibreOffice is best (`soffice` on the PATH; free from libreoffice.org). On Windows or macOS with Microsoft Word, `pip install docx2pdf` also works.

**Default: write the DOCX yourself** with python-docx, following this layout:
- A4, 2 cm margins, Calibri 10.5 pt body, dark navy headings (#1F3A5F), footer with page numbers and "<Candidate> | <Company> <Role> prep pack".
- Page 1: a small bold grey uppercase line "24-HOUR INTERVIEW PREP PACK", the role as a large title, then company, "Prepared for <name>" and the date. Below it a two-cell box: left cell navy with the score in large white type and "MATCH SCORE / 100"; right cell the one-line reason and the formula in small type. Then the Snapshot.
- Each of the seven sections starts on a new page with a numbered heading ("2. JD-to-CV match table").
- Tables: shaded header row (#DCE6F1) repeated on each page, fixed column widths (match table about 5.2 / 1.8 / 8 / 2 cm). Rating cells coloured Strong #C6EFCE, Partial #FFEB9C, Missing #FFC7CE.
- Numbered lists restart at 1 (number them in the text, for example "1. ", rather than relying on Word list styles, which can run on from the previous list).
- Questions numbered Q1 to Q15 across the three sub-headings Technical / Role-specific / Behavioural. Under each: "Why they ask:" in grey italics, the answer (STAR answers with bold Situation/Task/Action/Result labels), an optional red bold "Flag:" line, and an italic navy "CV source:" line.
- Gap plan and company research as tables; the 5 questions to ask as a numbered list (question in bold, the JD reason in italics).
- The final checklist uses "☐" tick boxes.

Then convert to PDF, trying in order: `soffice --headless --convert-to pdf <file>.docx` (if `soffice` is not on the PATH, check LibreOffice's default install folder before giving up: `Program Files/LibreOffice/program` on Windows, inside `LibreOffice.app` on macOS), then `docx2pdf`, then build the PDF directly with reportlab from the same content. Open the PDF (or render a page) and check nothing overflows or is cut off.

**Optional shortcut:** if `scripts/build_pack.py` exists next to this file, you can put the content in a JSON file shaped like `examples/*-content.json` and run `python scripts/build_pack.py content.json --out .` instead. It applies the layout above, recomputes the score, runs the quality checks and makes the PDF. Each gap plan row's `requirement` must repeat its match table row's text exactly; its `item` is the short label printed in the Gap column. For a first stage with no human, set `company_angle.questions_heading` and `company_angle.questions_note`. The rules in this file win over the script: if the script cannot produce something this file requires, fix the content or build the DOCX yourself, and convert to PDF after the last edit. If the script or the example is missing, ignore this and use the default.

**Markdown output:** if no code can be run, output the full pack as Markdown: a `#` title line, the score as "**Match score: N / 100**" with the reason and formula, then the seven sections as `##` headings in the same order, tables as Markdown tables with a Rating column, questions as `### Q1. ...` with **Situation/Task/Action/Result** labels, "Flag:" and "CV source:" lines, and the checklist as `- [ ]` items. Start with one line telling the user the DOCX/PDF could not be generated here and that they can paste the Markdown into Word or Google Docs.

## 6. Quality checks before handing over

- All seven sections present, in order.
- Score matches the formula and the table.
- Exactly 3 selling points (labelled "Strength to build" items count for a very short CV), 3 gaps, 5 questions to ask; 13 to 17 interview questions across all three groups.
- Every answer has a CV source; no number, employer or tool appears that is not in the CV.
- Re-read every selling point and answer against its CV source: no verb or scope stronger than the CV's own words.
- Every Missing/Partial row in the match table has a gap plan row.
- No phone numbers, emails, street addresses or profile URLs anywhere in the pack.
- Schedule covers Hour 0 to Hour 24 and ends with the 30-minute checklist.

Then reply with the two file names, the match score with its reason, and the top 3 gaps in one short paragraph.

## Reference output (optional)

If the `examples/` folder is present, `telus-digital-senior-rater-prep-pack.pdf` is a finished pack for a TELUS Digital Senior Rater JD: match its depth, tone and layout. The candidate's name and place names in it are replaced with placeholders for publication only; in real packs use the candidate's name and follow hard rule 6. This file alone is enough to build a pack without it.

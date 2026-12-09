# jd-interview-prep-pack

An Agent Skill that turns a job description and your CV into a print-ready **24-Hour Interview Prep Pack** (DOCX and PDF). Use it when you have an interview or assessment coming up and want to prepare for that exact job, built only from what your CV actually says.

The pack always has seven sections, in this order:

1. **Snapshot**: the role in plain words, seniority, how selection works, match score out of 100, top 3 selling points, top 3 gaps
2. **JD-to-CV match table**: every JD line mapped to CV evidence, rated Strong / Partial / Missing
3. **About 15 likely questions with answer drafts**: Technical, Role-specific, Behavioural; STAR answers built only from CV facts, each naming the CV line it relies on
4. **Short revision notes** on each skill or method the JD names
5. **Gap plan**: an honest line to say in the interview, plus one thing to practise tonight
6. **Company and role angle**: what to research (from the JD's own clues) and 5 questions to ask
7. **24-hour schedule**, ending in a 30-minute final review checklist

It never invents experience. Where the CV says *what* you did but not *how*, the answer leaves a `[bracketed prompt]` for you to fill from memory, and weak spots are flagged instead of bluffed.

> **Note:** the match score is a guide, not a verdict. It follows a fixed formula, but some Strong/Partial/Missing calls need judgement, so two runs on the same JD and CV can differ by about 5 to 7 points.

---

## Example: a real, messy input

**Input 1: the job description**, pasted as copied from a job board, run-together headings and all (excerpt):

```
About the job
Join our elite team of Senior Raters as a critical contributor to high-quality validation data that directly influences product development and quality assurance for leading search engines and AI technologies.This flexible, remote opportunity allows you to apply your analytical and research skills to evaluate search results and AI-generated content ...
A Day in the Life of a Quality Assurance RaterIn this role, you'll conduct analytical assessments of search results and AI responses ...
Key Responsibilities
Evaluate search results and AI-generated content for quality, relevance, accuracy, and usefulness.
Conduct online research to verify information and support rating decisions.
Document edge cases, guideline gaps, and task-related issues.
...
TELUS Digital AI CommunityOur global AI Community is a vibrant network of 1 million+ contributors ...
Qualification path
Candidates will complete project-specific training and qualification assessments before joining the program. ...
Basic Requirements
Working as a freelancer with excellent communication skills in Hindi & English.
Resident in India for the last 5 consecutive years.
Familiarity with current and historical business, media, sports, news, social media, and cultural affairs.
...
Preferred Qualifications
Experience in quality assurance, content moderation, data annotation, research, journalism, editing, or information verification.
...
Additional language skills may be beneficial depending on project requirements.
```

**Input 2: the CV**, a 2-page PDF (short excerpt, private details replaced):

```
ANMOL SHARMA
AI Agent Workflow Builder | Claude, Agentic AI, Automation and Content
[City], [State], India | [phone] | [email] | [LinkedIn URL]

AI TRAINING AND EVALUATION EXPERIENCE
• Outlier (Scale AI) | AI Trainer | March 2026 to Present. Evaluated LLM responses for accuracy,
  safety and reasoning through prompt testing and edge-case analysis; completed paid
  prompt-evaluation tasks against detailed rubrics.
• Lionbridge AI | AI Training Expert | February 2026 to Present. Contributed to 4 to 5 multimodal
  AI data projects: voice recordings, Hindi audio transcription, image labelling ...
• Welo Data | AI Trainer, Maps Localisation | April 2026 to June 2026. Evaluated map data and
  local search results for accuracy and local relevance in [State], India.
```

The skill was given exactly these two files (the full JD text and the full CV PDF), with no other instructions.

## The output it produced (key excerpts)

> The inputs above are short excerpts. The pack below was built from the full JD and the full 2-page CV, which is why it scores 78. Running the skill on these excerpts alone gives a lower score (about 45 to 50), because the excerpt CV holds less evidence.

Full pack: **[examples/telus-digital-senior-rater-prep-pack.pdf](jd-interview-prep-pack/examples/telus-digital-senior-rater-prep-pack.pdf)** (12 pages; [DOCX version](jd-interview-prep-pack/examples/telus-digital-senior-rater-prep-pack.docx))

**Snapshot: it read the hiring process, not just the duties**

> **Match score: 78 / 100.** Up: current rating work at Outlier, Alignerr and Welo Data. Down: little Hindi evidence, no news, sports or culture breadth, and no written rationales or calibration shown.
>
> **How selection works:** There may be no classic interview. The JD says you join only after project-specific training and qualification assessments, then face ongoing quality reviews. So this pack prepares you mainly for a guideline-based rating test (search and AI tasks, likely in English and Hindi), plus any short screening call.
>
> **Top gap:** Hindi: the JD asks for excellent Hindi communication; the CV only shows Hindi audio transcription (Lionbridge AI).

**Match table: honest ratings, evidence quoted from the CV**

| Requirement | Must / Pref. | CV evidence | Rating |
|---|---|---|---|
| Evaluate search results and AI-generated content for quality, relevance, accuracy and usefulness | Must | Outlier (Scale AI): evaluated LLM responses for accuracy, safety and reasoning. Welo Data: evaluated map data and local search results for accuracy and local relevance in [State]. | **Strong** |
| Document edge cases, guideline gaps and task-related issues | Must | Outlier: 'prompt testing and edge-case analysis'. No mention of writing up guideline gaps or task issues. | **Partial** |
| Working as a freelancer with excellent communication skills in Hindi and English | Must | Freelance: concurrent engagements (Alignerr, Outlier, Lionbridge AI). English: 210+ hours of live instruction, former English Language Trainer. Hindi: only Hindi audio transcription (Lionbridge AI); spoken and written fluency not stated. | **Partial** |
| Additional language skills (may be beneficial depending on project) | Preferred | No evidence in CV. | **Missing** |

Residency and equipment go in a separate, unscored "Eligibility checks" list.

**An answer draft: STAR from real CV facts, with its source**

> **Q3. Walk us through how you evaluate an AI-generated response.**
> *Why they ask: JD: evaluate AI-generated content for quality, accuracy and usefulness.*
> **Situation:** At Outlier (Scale AI) I work on paid prompt-evaluation tasks where LLM responses are scored against detailed rubrics.
> **Task:** Judge each response for accuracy, safety and reasoning, and catch where it breaks.
> **Action:** I check whether it followed every part of the instruction, verify factual claims, look at whether the reasoning actually supports the conclusion, and check safety. I also test the prompt with edge cases to see where the model fails. [Add one concrete example of a failure you caught, without client details.]
> **Result:** Rubric-scored evaluations delivered as paid work; I have continued on the project since March 2026.
> *CV source: Outlier (Scale AI), AI Trainer, March 2026 to present: 'Evaluated LLM responses for accuracy, safety and reasoning through prompt testing and edge-case analysis ...'*

**When the CV has nothing, it says so instead of inventing a story**

> **Q15. Tell us about a time you received critical feedback on your work.**
> [No feedback story is on the CV. Pick a real one from your rating or teaching work: what the reviewer said, what you changed, and how your next scores or reviews looked.]
> **Flag: No CV evidence. Prepare a true story tonight; do not invent one.**

**Gap plan row**

| Gap | Rating | What to say in the interview | Tonight (under 1 hour) |
|---|---|---|---|
| Hindi communication | Partial | "I have used Hindi in paid AI data work, including Hindi audio transcription." Then state your real level honestly. | Read one Hindi news article, write a 5-line summary in Hindi, and rate 5 Hindi or Hinglish queries. |

**The last hours of the schedule: a mock of the real test format**

| Hours | Block | What to do |
|---|---|---|
| Hour 19.5 to Hour 21.5 | Timed mock test | 20 rating tasks (mix of search and AI) in 60 minutes with rationales, then 60 minutes checking each against the guidelines. |
| Hour 23 to Hour 23.5 | Final review | Work through the 30-minute checklist. |

---

## Install

### Claude Code

```
git clone https://github.com/anmol5648815-commits/jd-interview-prep-pack.git
```

Copy the `jd-interview-prep-pack` folder (the one containing `SKILL.md`) into your skills folder:

- **For all your projects:** `~/.claude/skills/jd-interview-prep-pack/` (on Windows: `%USERPROFILE%\.claude\skills\jd-interview-prep-pack\`)
- **For one project only:** `.claude/skills/jd-interview-prep-pack/` inside that project

If this is your first skill, restart Claude Code once so it finds the folder. Then just ask, for example *"I have an interview tomorrow, prepare me for this job"* with your JD and CV, or call it by name with `/jd-interview-prep-pack`.

To make the DOCX and PDF, install once:

```
pip install python-docx reportlab
```

For the best PDFs, also install [LibreOffice](https://www.libreoffice.org/) (free). On Windows or macOS with Microsoft Word, `pip install docx2pdf` works too. If nothing can be installed, the skill writes the pack as Markdown instead.

### Other tools

`SKILL.md` uses the open Agent Skills format (a `name` and `description` header, then plain instructions), so the same file works in **Codex, Cursor and GitHub Copilot**: put the folder wherever that tool reads skills from, or paste `SKILL.md` into a chat and ask it to follow the file exactly. `SKILL.md` is self-contained. The helper script `scripts/build_pack.py` is optional, and the skill builds the documents without it.

## What's in this repo

```
README.md
jd-interview-prep-pack/
  SKILL.md              the skill (everything needed is in this file)
  CHANGELOG.md          every change made after testing on unseen JDs
  scripts/build_pack.py optional helper: JSON content -> DOCX + PDF, with quality checks
  examples/             a finished pack (PDF, DOCX) and the content file that built it
```

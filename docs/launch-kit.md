# Launch kit (drafts, not posted)

Drafts for announcing v1.9. Nothing here has been posted. Every claim matches the repo: no user counts, stars or outcomes are invented. Replace `<link>` with the repo URL: https://github.com/anmol5648815-commits/jd-interview-prep-pack

Attach `docs/images/pack-page-1.png` (or the social preview) wherever an image is allowed.

---

## LinkedIn post

> I built an open-source AI skill for the night before an interview.
>
> Give it a job description and your CV. It gives you a print-ready prep pack for that exact job:
>
> • a match score out of 100, with every JD line mapped to evidence in your CV
> • about 15 likely questions, with STAR answer drafts built only from your real experience
> • an honest gap plan: what to say, and one thing to practise tonight
> • an hour-by-hour schedule that ends with a timed mock of the actual selection format
>
> The rule I cared about most: it never invents. If your CV says what you did but not how, it leaves a [bracketed prompt] for you to fill in. If there's no evidence at all, it tells you to say so in the interview instead of bluffing.
>
> Every rule in it came from a test run that went wrong; the changelog lists each one.
>
> It's a single SKILL.md file: works in Claude and Claude Code, and you can paste it into any other chatbot. MIT licensed, free.
>
> <link>
>
> If you try it before a real interview, I'd love to hear what it got right and wrong.
>
> #InterviewPrep #JobSearch #Claude #AI #CareerAdvice

---

## X thread

**1/**
Interview tomorrow? I open-sourced an AI skill that turns a job description + your CV into a 24-hour prep pack (DOCX/PDF).

The catch: it's built to never make things up about you. 🧵
<link>

**2/**
What you get, always in this order:
1. Snapshot + match score /100
2. JD-to-CV match table (Strong / Partial / Missing)
3. ~15 likely questions with STAR drafts
4. Revision notes
5. Gap plan
6. Company angle + 5 questions to ask
7. Hour-by-hour schedule

**3/**
Every answer names the CV line it's built from.

No evidence? It writes "I haven't done X yet; the closest is Y" and flags it in red. Your CV says *what* but not *how*? You get a [bracketed prompt] to fill from memory.

**4/**
The score is a fixed formula: Strong = 1, Partial = 0.5, Missing = 0, 70% Must / 30% Preferred.

One row per JD line, with strict rules, so the same JD gives the same table. Eligibility (visa, location, dates) is checked but not scored.

**5/**
It also reads the hiring process. Live coding round? The schedule ends with a timed 90-min mock. Complaint role-play for a retail job? You rehearse that. AI voice interview? You record yourself answering 8 questions.

**6/**
It strips your phone, email, address and profile links from the pack, so you can print it or share it.

**7/**
It's one Markdown file (Agent Skill format): Claude, Claude Code, or paste it into any LLM. MIT.

3 fictional test runs (tech, retail, fresher) with pass/fail for every check are in the repo. Feedback very welcome.
<link>

---

## Reddit: r/ClaudeAI

**Title:** I made an Agent Skill that turns a JD + CV into a 24-hour interview prep pack, built to never invent experience

**Body:**

I've been building a skill for interview prep and wanted to share it and get feedback on the rules.

**What it does:** you give Claude a job description and your CV; it produces a DOCX + PDF with a match score, a JD-to-CV match table, ~15 likely questions with STAR answer drafts, revision notes, a gap plan, questions to ask, and an hour-by-hour schedule to the interview.

**The part I think is interesting for this sub:** most of the work went into making the output honest and repeatable.

- "Restate, never upgrade": the answer has to use the CV's own verbs. If the CV says "taught X", the answer can't say "evaluated X". Every answer cites the CV line it came from.
- When the CV says *what* but not *how*, the answer leaves a bracketed prompt rather than inventing steps.
- The match table is one row per JD line with strict rules for duplicates, alternatives and eligibility lines, because early versions gave 15-point score swings on re-runs of the same JD.
- If the selection is a coding test, role-play or AI interview, the schedule ends with a timed mock of that format.

Every rule came from a failed test run; the CHANGELOG has the problem → fix table for each version (v1.1 to v1.9).

**Install:** upload the folder as a ZIP in Claude.ai, or drop it in `~/.claude/skills/` for Claude Code. It also has a Markdown-only mode for when there's no code execution.

Repo (MIT): <link>

I'd especially like to know: does it hold up on your JDs, and did the skill trigger when you expected it to?

---

## Reddit: r/cscareerquestions

> Check the sub's self-promotion rules before posting; this is written as a resource post, not an ad.

**Title:** Free tool: turn a job posting + your resume into a prep plan for tomorrow's interview (open source, no signup)

**Body:**

I made a free, open-source prompt file ("Agent Skill") for the last 24 hours before an interview. You load it into Claude (it's also written to work when pasted into ChatGPT or another chatbot, though I've only tested it in Claude) along with the job posting and your resume, and it builds a prep pack:

- A table mapping every line of the posting to your resume, rated Strong / Partial / Missing, with a score
- ~15 likely questions (technical, role-specific, behavioural) with answer drafts built only from what's actually on your resume
- For each gap, an honest thing to say and one thing to practise tonight
- An hour-by-hour plan, including sleep, ending with a timed mock of the real format (live coding, system design, OA, etc.)

The main design goal was that it doesn't make up experience. If you haven't done something, the draft says so and suggests how to bridge it; if your resume is vague, it leaves a [fill this in] prompt.

There's an example for a mid-level backend role with a live coding + system design loop, and one for a new-grad data-analyst internship, both with fictional people.

Repo: <link>

Feedback welcome, especially where it rated something wrong.

---

## PR description: adding the skill to awesome-claude-skills lists

Candidate lists (checked 10 December 2026, all active):

- [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)
- [travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills): its CONTRIBUTING.md now requires "social proof" for skill submissions, so submit there after the repo has some real usage (stars, issues, shared results).
- [BehiSecc/awesome-claude-skills](https://github.com/BehiSecc/awesome-claude-skills)

Read each list's CONTRIBUTING.md and match its entry format and section (usually "Career", "Productivity" or "Writing") before opening the PR.

**List entry (one line):**

```markdown
- [jd-interview-prep-pack](https://github.com/anmol5648815-commits/jd-interview-prep-pack) - Turns a job description and CV into a 24-hour interview prep pack (DOCX/PDF): match score, STAR answers built only from CV facts, gap plan and hour-by-hour schedule.
```

**PR title:** Add jd-interview-prep-pack (interview preparation skill)

**PR body:**

> Adds **jd-interview-prep-pack**, an Agent Skill that turns a job description and a CV into a print-ready 24-hour interview prep pack (DOCX/PDF, or Markdown when files can't be made).
>
> - **Format:** a single `SKILL.md` following the Agent Skills spec (`name`, `description`, `license`), self-contained, plus an optional Python helper script.
> - **What it produces:** match score with a fixed formula, JD-to-CV match table, ~15 questions with STAR drafts that each cite a CV line, revision notes, gap plan, company angle, hour-by-hour schedule.
> - **Guardrails:** never invents CV facts, restates the CV's verbs without upgrading them, strips contact details, flags weak evidence.
> - **Evidence:** three fictional test runs with outputs and pass/fail checks in `examples/`; a changelog documenting each rule's origin.
> - **License:** MIT.
>
> Placed under <section>, alphabetically. Happy to adjust the wording or section.

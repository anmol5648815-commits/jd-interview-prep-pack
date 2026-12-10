<div align="center">

# 24-Hour Interview Prep Pack

**Give it a job description and your CV. Get a print-ready prep pack for that exact job, built only from what your CV actually says.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.9.1-1F3A5F.svg)](CHANGELOG.md)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-orange.svg)](https://agentskills.io/specification)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-tested-success.svg)](#claude-code)
[![Any LLM](https://img.shields.io/badge/ChatGPT%20%C2%B7%20Qwen%20%C2%B7%20any%20LLM-paste%20the%20file-lightgrey.svg)](#any-other-llm-chatgpt-qwen-gemini-)

<img src="docs/images/pack-page-1.png" alt="Page 1 of a generated prep pack: match score 56/100, snapshot, selling points and gaps" width="520">

<sub>Page 1 of a real pack from the <a href="examples/01-tech-backend-engineer/">tech test run</a> (fictional candidate and company).</sub>

</div>

---

## Why it exists

You have an interview tomorrow. Generic advice ("research the company", "use STAR") doesn't help, and asking a chatbot for answers tends to produce confident stories about things you never did.

This skill does the opposite. It maps every line of the job description to evidence in your CV, scores the match with a fixed formula, drafts answers from your real experience (naming the CV line each one uses), and is blunt about gaps. Where your CV says *what* you did but not *how*, it leaves a `[bracketed prompt]` for you to fill from memory instead of inventing it.

## What you get

One DOCX and one PDF (or Markdown, if the tool can't make files), always in these seven sections:

| # | Section | What's in it |
|---|---|---|
| 1 | **Snapshot** | The role in plain words, seniority, how selection works, **match score / 100**, top 3 selling points, top 3 gaps |
| 2 | **JD-to-CV match table** | Every JD line, Must or Preferred, the CV evidence, rated Strong / Partial / Missing; plus unscored eligibility checks (right to work, dates, availability) |
| 3 | **~15 likely questions with answer drafts** | Technical, Role-specific, Behavioural. STAR answers from CV facts, each with a *CV source* line and a red *Flag* where the evidence is thin |
| 4 | **Short revision notes** | One block per skill, tool or method the JD names |
| 5 | **Gap plan** | For each weak spot: an honest line to say, and one thing to practise tonight (under an hour) |
| 6 | **Company and role angle** | What to research, from the JD's own clues, and 5 questions to ask |
| 7 | **24-hour schedule** | Hour 0 to Hour 24, including sleep, ending in a timed mock of the real selection format and a 30-minute checklist |

**Guardrails:** never invents employers, dates, numbers, tools or results · restates your CV's verbs without upgrading them ("taught" never becomes "led") · strips your phone, email, address, home city and profile links from the pack · flags weak evidence instead of bluffing.

## Quick start (under 60 seconds)

You need two things: the job description (pasted text, PDF or DOCX) and your CV.

### Claude.ai

1. Download [`jd-interview-prep-pack.zip`](https://github.com/anmol5648815-commits/jd-interview-prep-pack/releases/latest) from the latest release (or zip the `jd-interview-prep-pack/` folder yourself, keeping the folder inside the ZIP).
2. In Claude.ai, open **Plugins** in the sidebar (older layout: **Customize › Skills**) and upload the ZIP. Skills need **code execution / file creation** turned on in Settings › Capabilities.
3. Start a chat, attach your CV and the JD, and say *"Prepare me for this job."*

See Anthropic's guide: [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Claude Code

```bash
git clone https://github.com/anmol5648815-commits/jd-interview-prep-pack.git
mkdir -p ~/.claude/skills
cp -r jd-interview-prep-pack/jd-interview-prep-pack ~/.claude/skills/
pip install python-docx reportlab
```

On Windows (PowerShell), the copy step is `Copy-Item -Recurse jd-interview-prep-pack\jd-interview-prep-pack $HOME\.claude\skills\`.

Then in Claude Code: *"I have an interview tomorrow. Here's the JD and my CV: prepare me."* or `/jd-interview-prep-pack`. For the best PDFs also install [LibreOffice](https://www.libreoffice.org/) (free); without it the skill falls back to `docx2pdf` or `reportlab`.

### Any other LLM (ChatGPT, Qwen, Gemini, ...)

1. Open [the raw SKILL.md](https://raw.githubusercontent.com/anmol5648815-commits/jd-interview-prep-pack/main/jd-interview-prep-pack/SKILL.md) and copy all of it.
2. Paste it into a new chat, then add: *"Follow this file exactly. Here is the JD: ... Here is my CV: ..."*

`SKILL.md` is self-contained. If the chat can't run code, the file tells the model to output the pack as Markdown in the same seven sections, which you can paste into Word or Google Docs. This path has been designed for, but not yet tested on, ChatGPT or Qwen: if you try it, please [share your result](https://github.com/anmol5648815-commits/jd-interview-prep-pack/issues/new?template=share-your-result.yml).

## A real input → output example

From [test run 01](examples/01-tech-backend-engineer/) (all names fictional). **Input:** a Backend Engineer (Python) JD with a live coding round and a system design interview, and a 1-page CV:

```text
PRIYA RAMAN
Utrecht, Netherlands | priya.raman@example.com | +31 6 5550 0123 | linkedin.com/in/...

Brightloop B.V. | Software Engineer | March 2022 to present
- Built and maintained REST APIs in Python (Django REST Framework) for an
  invoicing product used by 1,200 business customers.
- Wrote pytest unit and integration tests; raised test coverage of the billing
  service from 48% to 81%.
- Wrote and tuned PostgreSQL queries; cut the monthly revenue report query from
  40 seconds to 3 seconds by adding indexes.
...
```

> The input above is a short excerpt. The pack was built from the full CV in [test run 01](examples/01-tech-backend-engineer/input-cv.md), which is why it scores 56. Running the skill on this excerpt alone gives a lower score, because the excerpt CV holds less evidence.

**Output** ([full PDF](examples/01-tech-backend-engineer/larkspur-freight-backend-engineer-prep-pack.pdf), 13 pages). Contact details and home city are gone; the score is 56 / 100, with every row shown:

| Requirement | Must / Pref. | CV evidence | Rating |
|---|---|---|---|
| Design, build and maintain REST APIs in Python (FastAPI or Django). | Must | Brightloop: "Built and maintained REST APIs in Python (Django REST Framework) ..." | **Strong** |
| Deploy and monitor services on AWS using Docker and CI/CD pipelines. | Must | Deploy: GitHub Actions → Docker → AWS ECS. Monitor: CloudWatch listed under skills, no example. | **Partial** |
| Join the on-call rotation and help resolve production incidents. | Must | No evidence in CV. | **Missing** |

An answer built from a real CV line, with the gap left for the candidate to fill:

> **Q2. A PostgreSQL query has become slow. How do you find and fix the cause?**
> **Situation:** At Brightloop the monthly revenue report query took 40 seconds. **Task:** Make the report fast enough to use without changing its results. **Action:** I tuned the query and added indexes. *[Say how you found the slow part, for example reading the EXPLAIN plan, and which columns you indexed.]* **Result:** The query went from 40 seconds to 3 seconds.
> *CV source: Brightloop: "Wrote and tuned PostgreSQL queries; cut the monthly revenue report query from 40 seconds to 3 seconds by adding indexes."*

And where the CV has nothing, it says so:

> **Q8. You are on call and the booking API starts returning errors at 2 a.m. What do you do?**
> Honest answer: I haven't been on an on-call rotation yet. The closest I have is running deployments for three services at Brightloop ...
> **Flag: No on-call or incident experience on the CV. Say so plainly; then show the approach.**

More examples: a [non-tech retail manager](examples/02-non-tech-assistant-store-manager/) and a [fresher data-analyst intern](examples/03-fresher-data-analyst-intern/), with pass/fail results for every check in [examples/README.md](examples/README.md).

## How the score works

Strong = 1, Partial = 0.5, Missing = 0, one row per JD line.

`score = 70 × (Must points ÷ Must rows) + 30 × (Preferred points ÷ Preferred rows)`, or `100 × points ÷ rows` when the JD lists fewer than 2 preferred items. Eligibility lines (right to work, location, availability) are listed but not scored.

## FAQ

**Does my CV leave my computer?** It goes wherever you run the skill. See [Privacy](#privacy).

**Will it write answers for things I haven't done?** No. Missing evidence becomes an honest "I haven't done X yet; the closest is Y" answer, flagged in red.

**Why is my score lower than I expected?** Skills listed with no example, personal projects and volunteering count as Partial; only jobs, contracts, client work and formal qualifications can be Strong (unless the JD line itself accepts project work). The score is a guide to where to spend your 24 hours, not a verdict.

**Do two runs give the same score?** The rows are fixed by strict rules, so runs build the same table. Some Strong/Partial calls still need judgement; in testing, repeat runs of one JD differed by up to about 5 points.

**My interview isn't in 24 hours.** The schedule still works: treat Hour 0 to Hour 24 as your plan and stretch it.

**Can I use it in another language?** The rules cover non-English JDs and CVs (the pack is written in your language, with original quotes kept), but this hasn't been tested yet.

## Limitations

- It only knows what's in your CV. A thin CV gives a thin pack, with many bracketed prompts to fill in.
- Interview questions are predictions from the JD, not leaks. Real interviews will differ.
- Revision notes are short refreshers, not courses.
- Tested in Claude Code with Claude. Other LLMs and Claude.ai uploads follow the same file but haven't been tested by the maintainer yet.
- DOCX/PDF output needs Python with `python-docx` (and LibreOffice or Word for the nicest PDF). Otherwise you get Markdown.

## Privacy

- The skill itself sends nothing anywhere: no network calls, no telemetry, no external services. The helper script only reads your content file and writes the DOCX/PDF to your folder.
- Your CV is processed by whichever AI tool you run it in (Claude, ChatGPT, etc.), under that provider's terms. In Claude Code the files stay in your local folder; the text you share is sent to the model.
- The finished pack strips your phone, email, address, home city and profile links, so it is safer to print or share.
- Everything in `examples/` is fictional.

## Repository layout

```text
jd-interview-prep-pack/        the skill: copy this folder
  SKILL.md                     the instructions (everything needed is in this file)
  scripts/build_pack.py        optional helper: content JSON -> DOCX + PDF, with quality checks
  examples/                    reference pack the skill can match (TELUS Digital Senior Rater)
examples/                      3 test runs: inputs, outputs and pass/fail report
tests/verify_examples.py       automated checks for the example packs
docs/                          images, launch kit
```

## Contributing

Bug reports, rule fixes and real-world results are very welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). The most useful contribution is a run on your own JD with a note on what the skill got wrong (remove personal details first).

## Changelog

Every rule in `SKILL.md` came from a failed test run. See [CHANGELOG.md](CHANGELOG.md) for what broke and what changed in each version, v1.1 to v1.9.1.

## License

[MIT](LICENSE)

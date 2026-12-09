"""Check every finished pack in examples/ against the SKILL.md quality checks.

Usage:  python tests/verify_examples.py            (from the repo root)
Needs:  pip install pypdf

Each examples/<case>/ folder holds input-jd.md, input-cv.md, content.json and the built PDF.
For each case this prints PASS/FAIL per check and exits non-zero if any check fails.
"""

import glob
import json
import os
import re
import sys

from pypdf import PdfReader

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECTIONS = ["1. Snapshot", "2. JD-to-CV match table", "3. Likely interview questions with answer drafts",
            "4. Short revision notes", "5. Gap plan", "6. Company and role angle", "7. 24-hour schedule"]
POINTS = {"strong": 1.0, "partial": 0.5, "missing": 0.0}


def score(rows):
    must = [r for r in rows if r["type"].lower().startswith("must")]
    pref = [r for r in rows if not r["type"].lower().startswith("must")]
    pts = lambda rs: sum(POINTS[r["rating"].lower()] for r in rs)
    raw = 100 * pts(rows) / len(rows) if len(pref) < 2 else 70 * pts(must) / len(must) + 30 * pts(pref) / len(pref)
    return int(raw + 0.5 + 1e-9), raw


def contact_tokens(cv):
    """Contact details and home location from the CV header (first lines before the first section)."""
    toks = set(re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", cv))
    toks |= {m.strip() for m in re.findall(r"\+?\d[\d ]{8,}\d", cv)}
    toks |= set(re.findall(r"(?:linkedin\.com|github\.com)/[\w/-]+", cv))
    header = "\n".join(l for l in cv.splitlines()[:6] if not l.startswith("<!--"))
    for part in re.split(r"[|·,\n]", header):
        part = part.strip()
        if re.search(r"\d+ \w+ (Road|Street|Lane)", part):
            toks.add(part)
    return toks


def check_case(folder):
    results = []
    ok = lambda name, cond, detail="": results.append((name, bool(cond), detail))
    c = json.load(open(os.path.join(folder, "content.json"), encoding="utf-8"))
    cv = open(os.path.join(folder, "input-cv.md"), encoding="utf-8").read()
    jd = open(os.path.join(folder, "input-jd.md"), encoding="utf-8").read()
    home = re.search(r"<!-- home: ([^;]+?)(?:; allowed: (.+?))? -->", cv)
    pdfs = glob.glob(os.path.join(folder, "*-prep-pack.pdf"))
    ok("DOCX and PDF exist", pdfs and glob.glob(os.path.join(folder, "*-prep-pack.docx")))
    text = "\n".join(p.extract_text() for p in PdfReader(pdfs[0]).pages) if pdfs else ""
    flat = re.sub(r"\s+", " ", text)

    pos = [flat.find(s) for s in SECTIONS]
    ok("All 7 sections present, in order", all(p >= 0 for p in pos) and pos == sorted(pos), str(pos))

    s, raw = score(c["match_table"])
    ok("Score matches formula", s == c["match_score"], f"formula {raw:.2f} -> {s}, content {c['match_score']}")
    ok("Score printed on page 1", re.search(rf"\b{s}\b", re.sub(r'\s+', ' ', PdfReader(pdfs[0]).pages[0].extract_text())))

    snap = c["snapshot"]
    ok("3 selling points, 3 gaps, 5 questions to ask",
       len(snap["selling_points"]) == 3 and len(snap["gaps"]) == 3 and len(c["company_angle"]["questions_to_ask"]) == 5)
    qs = c["questions"]
    ok("13-17 questions in all three groups",
       13 <= len(qs) <= 17 and {q["category"] for q in qs} == {"Technical", "Role-specific", "Behavioural"}, str(len(qs)))
    ok("Every answer has a CV source", all(q.get("cv_source", "").strip() for q in qs))
    star = [q for q in qs if isinstance(q["answer"], dict)]
    ok("STAR answers have all four parts", star and all(all(q["answer"].get(k) for k in "STAR") for q in star), f"{len(star)} STAR answers")
    gap_reqs = {g["requirement"] for g in c["gap_plan"]}
    weak = [r["requirement"] for r in c["match_table"] if r["rating"].lower() != "strong"]
    ok("Every Partial/Missing row has a gap plan row", all(w in gap_reqs for w in weak), f"{len(weak)} weak rows")

    leaks = [t for t in contact_tokens(cv) if t.lower() in flat.lower()]
    if home:  # home city/region, except phrases taken from the JD (for example the job's own location)
        scrubbed = flat
        for phrase in (home.group(2) or "").split(","):
            if phrase.strip():
                scrubbed = scrubbed.replace(phrase.strip(), "")
        leaks += [h for h in home.group(1).split(",") if re.search(rf"\b{re.escape(h.strip())}\b", scrubbed)]
    ok("No contact details or home location in the PDF", not leaks, ", ".join(leaks))
    ok("No email, phone or profile URL pattern in the PDF",
       not re.search(r"[\w.+-]+@[\w-]+\.\w+|linkedin\.com/in|github\.com/|\+\d{2} ?\d", flat))

    # Grounding: every number in candidate-facing claims must appear in the CV or the JD.
    claims = " ".join(snap["selling_points"] + [r["evidence"] for r in c["match_table"]]
                      + [json.dumps(q["answer"]) for q in qs])
    claims = re.sub(r"\[[^\]]*\]", "", claims)  # bracketed fill-ins are prompts, not claims
    source = cv + " " + jd + " " + " ".join(q["question"] for q in qs)  # hypotheticals posed in a question
    nums = set(re.findall(r"(?<![\w.])\d[\d,]*(?:\.\d+)?", claims))
    ungrounded = sorted(n for n in nums if n not in source and n.replace(",", "") not in source)
    ok("Every number in claims appears in the CV or JD", not ungrounded, ", ".join(ungrounded))

    hours = [x["time"] for x in c["schedule"]]
    ok("Schedule runs Hour 0 to Hour 24 with a checklist",
       hours[0].startswith("Hour 0 ") and hours[-1].endswith("Hour 24") and 8 <= len(c["final_checklist"]) <= 12)
    return results


def main():
    failed = 0
    for folder in sorted(glob.glob(os.path.join(ROOT, "examples", "*", ""))):
        if not os.path.exists(os.path.join(folder, "content.json")):
            continue
        print(f"\n== {os.path.basename(os.path.normpath(folder))}")
        for name, passed, detail in check_case(folder):
            failed += not passed
            print(f"  {'PASS' if passed else 'FAIL'}  {name}" + (f"  ({detail})" if detail else ""))
    print(f"\n{'All checks passed.' if not failed else f'{failed} check(s) failed.'}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()

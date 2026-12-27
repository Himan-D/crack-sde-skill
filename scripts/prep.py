#!/usr/bin/env python3
"""Zero-dependency CLI for crack-sde-skill: stats, topic picker, and sprint planner."""

import argparse
import json
import random
import re
from pathlib import Path

DOMAINS_DIR = Path(__file__).resolve().parent.parent / "references" / "domains"

ROLE_DOMAINS = {
    "new-grad": [
        "2. Algorithms",
        "4. Data Structures",
        "9. Problem-solving and Coding",
        "6. Low-Level Design & Object-Oriented Design",
        "5. Databases",
    ],
    "backend": [
        "5. Databases",
        "13. System Design",
        "12. System Architecture",
        "6. Low-Level Design & Object-Oriented Design",
        "14. Testing, Reliability & Observability",
        "11. Security Engineering & Authentication",
        "2. Algorithms",
        "4. Data Structures",
    ],
    "ai-engineer": [
        "1. Agentic AI, LLM Engineering, and AI System Design",
        "13. System Design",
        "14. Testing, Reliability & Observability",
        "5. Databases",
        "2. Algorithms",
    ],
    "staff": [
        "13. System Design",
        "12. System Architecture",
        "1. Agentic AI, LLM Engineering, and AI System Design",
        "3. Cloud, DevOps & Infrastructure",
        "11. Security Engineering & Authentication",
        "14. Testing, Reliability & Observability",
    ],
}


def load_domains():
    domains = []
    for path in sorted(DOMAINS_DIR.glob("*.md")):
        current = None
        for line in path.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^## (\d+\. .+?)\s+\(\d+ items:", line)
            if m:
                current = {"name": m.group(1), "file": path.name, "items": []}
                domains.append(current)
                continue
            if current and re.match(r"^\s*-\s*\[[ xX]\]\s+", line):
                prio = "P1"
                for p in ("P0", "P1", "P2"):
                    if f"[{p}]" in line:
                        prio = p
                        break
                text = re.sub(r"^\s*-\s*\[[ xX]\]\s+", "", line)
                text = re.sub(r"\s*\[P[012]\]\s*", "", text).strip()
                is_header = text.startswith("**") and text.endswith("**")
                clean_text = text.strip("*")
                current["items"].append(
                    {"title": clean_text, "priority": prio, "is_header": is_header}
                )
    return domains


def filter_domains(domains, query):
    if not query:
        return domains
    q = query.strip().lower()
    # 1. Exact domain number match (e.g. "13")
    if q.isdigit():
        exact_num = [d for d in domains if d["name"].split(".")[0] == q]
        if exact_num:
            return exact_num
    # 2. Exact title match after stripping "<num>. " (e.g. "System Design")
    exact_title = [d for d in domains if re.sub(r"^\d+\.\s*", "", d["name"]).lower() == q]
    if exact_title:
        return exact_title
    # 3. Substring fallback
    return [d for d in domains if q in d["name"].lower()]


def cmd_stats(args):
    domains = load_domains()
    rows = []
    total = p0 = p1 = p2 = 0
    for d in sorted(domains, key=lambda x: int(x["name"].split(".")[0])):
        leaves = [i for i in d["items"] if not i["is_header"]]
        c = len(leaves)
        c0 = sum(1 for i in leaves if i["priority"] == "P0")
        c1 = sum(1 for i in leaves if i["priority"] == "P1")
        c2 = sum(1 for i in leaves if i["priority"] == "P2")
        total += c
        p0 += c0
        p1 += c1
        p2 += c2
        rows.append({"domain": d["name"], "topics": c, "P0": c0, "P1": c1, "P2": c2})
    if getattr(args, "json", False):
        print(json.dumps({"total": {"topics": total, "P0": p0, "P1": p1, "P2": p2}, "domains": rows}, indent=2))
        return
    print(f"{'Domain':<52} {'Topics':>6} {'P0':>4} {'P1':>4} {'P2':>4}")
    print("-" * 74)
    for r in rows:
        print(f"{r['domain'][:51]:<52} {r['topics']:>6} {r['P0']:>4} {r['P1']:>4} {r['P2']:>4}")
    print("-" * 74)
    print(f"{'TOTAL':<52} {total:>6} {p0:>4} {p1:>4} {p2:>4}")


def cmd_pick(args):
    domains = filter_domains(load_domains(), args.domain)
    pool = []
    for d in domains:
        for item in d["items"]:
            if item["is_header"]:
                continue
            if args.priority and item["priority"] != args.priority.upper():
                continue
            pool.append((d["name"], item["priority"], item["title"]))
    if not pool:
        print("[]" if getattr(args, "json", False) else "No matching topics found.")
        return
    picks = random.sample(pool, min(args.n, len(pool)))
    if getattr(args, "json", False):
        print(json.dumps([{"domain": dom, "priority": prio, "topic": title} for dom, prio, title in picks], indent=2))
        return
    for dom, prio, title in picks:
        print(f"- [{prio}] {title}  ({dom})")


def cmd_drill(args):
    domains = filter_domains(load_domains(), args.domain)
    pool = []
    for d in domains:
        for item in d["items"]:
            if not item["is_header"] and item["priority"] == args.priority.upper():
                pool.append((d["name"], item["title"]))
    if not pool:
        print("No matching topics found.")
        return
    picks = random.sample(pool, min(args.n, len(pool)))
    print("6-Point Check: 1-2 min pitch | when NOT to use | trade-offs | failure modes | code/diagram | follow-ups\n")
    weak = []
    for idx, (dom, title) in enumerate(picks, 1):
        print(f"[{idx}/{len(picks)}] {title}  ({dom})")
        while True:
            raw = input("  Self-rate 0-4 (or q to quit): ").strip().lower()
            if raw == "q":
                break
            if raw in {"0", "1", "2", "3", "4"}:
                if int(raw) < 3:
                    weak.append((title, dom, int(raw)))
                break
            print("  Enter 0, 1, 2, 3, 4, or q.")
        if raw == "q":
            break
    if weak:
        print("\nTopics below interview-ready bar (< 3) — drill these next:")
        for title, dom, score in weak:
            print(f"  - [{score}/4] {title} ({dom})")
        if getattr(args, "weak_out", None):
            out_path = Path(args.weak_out)
            existing = out_path.read_text(encoding="utf-8") if out_path.exists() else "# Weak Spots to Re-Drill\n"
            lines = [f"- [ ] **{t}** (scored {s}/4) — _{d}_" for t, d, s in weak]
            out_path.write_text(existing.rstrip() + "\n" + "\n".join(lines) + "\n", encoding="utf-8")
            print(f"Saved {len(weak)} weak spot(s) to {out_path}")
    else:
        print("\nAll drilled topics scored 3+ (Interview-Ready)!")


def cmd_plan(args):
    domains = {d["name"]: d for d in load_domains()}
    target_names = ROLE_DOMAINS.get(args.role, ROLE_DOMAINS["backend"])
    selected = []
    for name in target_names:
        d = domains.get(name)
        if not d:
            continue
        p0_items = [i["title"] for i in d["items"] if i["priority"] == "P0" and not i["is_header"]]
        for t in p0_items:
            selected.append((name, t))

    days = max(1, args.days)
    per_day = max(1, (len(selected) + days - 1) // days)
    lines = [
        f"# SDE Prep Sprint — {args.role} ({days} days, {len(selected)} P0 topics)\n",
        "Target **3+ / 4** on the Interview Readiness Scale before checking off any topic.\n",
    ]
    for day in range(days):
        chunk = selected[day * per_day : (day + 1) * per_day]
        if not chunk:
            break
        lines.append(f"\n## Day {day + 1}")
        for dom, topic in chunk:
            lines.append(f"- [ ] **{topic}** — _{dom}_")
    output = "\n".join(lines) + "\n"
    if args.out:
        Path(args.out).write_text(output, encoding="utf-8")
        print(f"Wrote {len(selected)} P0 topics across {days} days to {args.out}")
    else:
        print(output)


def cmd_score(args):
    path = Path(args.file)
    if not path.exists() and args.file == "sde-prep-progress.md":
        home_path = Path.home() / ".sde-prep-progress.md"
        if home_path.exists():
            path = home_path
    if not path.exists():
        print(f"Progress file not found: {path}")
        return
    done = todo = 0
    by_domain = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\s*-\s*\[([ xX])\]\s+.*?—\s+_(.+?)_\s*$", line)
        if not m:
            continue
        is_done = m.group(1).lower() == "x"
        dom = m.group(2)
        by_domain.setdefault(dom, [0, 0])
        if is_done:
            done += 1
            by_domain[dom][0] += 1
        else:
            todo += 1
            by_domain[dom][1] += 1
    total = done + todo
    if total == 0:
        print("No checklist items found.")
        return
    pct = (done / total) * 100
    filled = int(pct // 5)
    bar = "#" * filled + "-" * (20 - filled)
    print(f"Overall P0 Readiness: [{bar}] {done}/{total} ({pct:.1f}%)\n")
    for dom, (d_cnt, t_cnt) in sorted(by_domain.items()):
        dtot = d_cnt + t_cnt
        dpct = (d_cnt / dtot) * 100
        print(f"  {dom:<52} {d_cnt:>3}/{dtot:<3} ({dpct:5.1f}%)")


STAR_CATEGORIES = [
    "1. Ownership & Bias for Action",
    "2. Conflict & Disagree/Commit",
    "3. Failure, Outage & Postmortem",
    "4. Ambiguity & Scoping",
    "5. Trade-offs & Tech Debt",
    "6. Influence & Mentorship",
]


def cmd_daily(args):
    domains = {d["name"]: d for d in load_domains()}
    dsa_names = ["2. Algorithms", "4. Data Structures", "9. Problem-solving and Coding"]
    sys_names = (
        ["1. Agentic AI, LLM Engineering, and AI System Design", "13. System Design"]
        if args.role == "ai-engineer"
        else ["13. System Design", "5. Databases", "12. System Architecture"]
    )
    dsa_pool = [
        (n, i["title"])
        for n in dsa_names
        if n in domains
        for i in domains[n]["items"]
        if not i["is_header"] and i["priority"] == "P0"
    ]
    sys_pool = [
        (n, i["title"])
        for n in sys_names
        if n in domains
        for i in domains[n]["items"]
        if not i["is_header"] and i["priority"] == "P0"
    ]
    dsa_pick = random.choice(dsa_pool)
    sys_pick = random.choice(sys_pool)
    star_pick = random.choice(STAR_CATEGORIES)
    if getattr(args, "json", False):
        print(
            json.dumps(
                {
                    "role": args.role,
                    "dsa": {"domain": dsa_pick[0], "topic": dsa_pick[1]},
                    "design_or_ai": {"domain": sys_pick[0], "topic": sys_pick[1]},
                    "behavioral_star": star_pick,
                },
                indent=2,
            )
        )
        return
    print(f"=== 10-Min Daily Warmup ({args.role}) ===")
    print(f"1. [Coding/DSA P0]   {dsa_pick[1]}  ({dsa_pick[0]})")
    print(f"2. [Design/AI P0]    {sys_pick[1]}  ({sys_pick[0]})")
    print(f"3. [Behavioral STAR] {star_pick}")
    print("\nTip: Pitch each in 1-2 min, state 1 failure mode, then check weak-spots.md.")


def main():
    parser = argparse.ArgumentParser(description="crack-sde-skill roadmap CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_stats = sub.add_parser("stats", help="Show domain and P0/P1/P2 counts")
    p_stats.add_argument("--json", action="store_true", help="Output JSON")
    p_stats.set_defaults(func=cmd_stats)

    p_pick = sub.add_parser("pick", help="Pick random drill topics")
    p_pick.add_argument("--domain", help="Filter by domain substring")
    p_pick.add_argument("--priority", default="P0", choices=["P0", "P1", "P2"])
    p_pick.add_argument("-n", type=int, default=5, help="Number of topics")
    p_pick.add_argument("--json", action="store_true", help="Output JSON")
    p_pick.set_defaults(func=cmd_pick)

    p_drill = sub.add_parser("drill", help="Interactive 0-4 readiness flashcard drill")
    p_drill.add_argument("--domain", help="Filter by domain number, exact name, or substring")
    p_drill.add_argument("--priority", default="P0", choices=["P0", "P1", "P2"])
    p_drill.add_argument("-n", type=int, default=5, help="Number of topics")
    p_drill.add_argument("--weak-out", help="Optional markdown file to append <3 weak spots")
    p_drill.set_defaults(func=cmd_drill)

    p_plan = sub.add_parser("plan", help="Generate a P0-first sprint plan")
    p_plan.add_argument("--role", default="backend", choices=sorted(ROLE_DOMAINS.keys()))
    p_plan.add_argument("--days", type=int, default=14)
    p_plan.add_argument("--out", help="Optional output markdown path")
    p_plan.set_defaults(func=cmd_plan)

    p_score = sub.add_parser("score", help="Score P0 readiness from sde-prep-progress.md")
    p_score.add_argument("--file", default="sde-prep-progress.md", help="Progress markdown path")
    p_score.set_defaults(func=cmd_score)

    p_daily = sub.add_parser("daily", help="10-minute daily warmup (1 DSA + 1 Design/AI + 1 STAR)")
    p_daily.add_argument("--role", default="backend", choices=sorted(ROLE_DOMAINS.keys()))
    p_daily.add_argument("--json", action="store_true", help="Output JSON")
    p_daily.set_defaults(func=cmd_daily)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

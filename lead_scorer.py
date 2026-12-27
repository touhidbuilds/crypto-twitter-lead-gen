#!/usr/bin/env python3
"""Score manually researched crypto-community admin leads.

Input CSV columns (see examples/sample_leads.csv):
  handle, followers, active_days_ago, paid_offer, monthly_access,
  platform, manual_payment, has_checkout, telegram_found,
  estimated_members, dms_open

Boolean columns accept: yes/no, true/false, 1/0.
Output: the same rows plus score and tier, deduplicated by handle
and sorted by score, highest first.
"""

import csv
import sys


def as_bool(value):
    return str(value).strip().lower() in {"yes", "true", "1", "y"}


def as_int(value, default=0):
    try:
        return int(float(str(value).strip() or default))
    except ValueError:
        return default


def score_lead(row):
    score = 0
    if as_bool(row.get("paid_offer")):
        score += 3
    if as_bool(row.get("manual_payment")):
        score += 5
    active = as_int(row.get("active_days_ago"), 999)
    if active <= 3:
        score += 2
    elif active <= 7:
        score += 1
    if as_bool(row.get("monthly_access")):
        score += 2
    if as_bool(row.get("telegram_found")):
        score += 2
    if as_bool(row.get("dms_open")):
        score += 2
    if str(row.get("platform", "")).strip().lower() in {"discord", "both"}:
        score += 2
    if as_int(row.get("estimated_members")) >= 30:
        score += 3
    if as_bool(row.get("has_checkout")):
        score -= 6
    if active > 30:
        score -= 6
    followers = as_int(row.get("followers"))
    if followers < 500 or followers > 30000:
        score -= 3
    return score


def tier_for(score):
    if score >= 12:
        return "A"
    if score >= 8:
        return "B"
    return "C"


def main(argv):
    if len(argv) != 3:
        print("usage: python3 lead_scorer.py <input.csv> <output.csv>")
        return 1
    with open(argv[1], newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    seen, scored = set(), []
    for row in rows:
        handle = str(row.get("handle", "")).strip().lstrip("@").lower()
        if not handle or handle in seen:
            continue
        seen.add(handle)
        score = score_lead(row)
        scored.append({**row, "score": score, "tier": tier_for(score)})
    scored.sort(key=lambda r: r["score"], reverse=True)
    if not scored:
        print("no leads found")
        return 1
    with open(argv[2], "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(scored[0].keys()))
        writer.writeheader()
        writer.writerows(scored)
    counts = {t: sum(1 for r in scored if r["tier"] == t) for t in "ABC"}
    print(f"{len(scored)} leads scored: A={counts['A']} B={counts['B']} C={counts['C']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

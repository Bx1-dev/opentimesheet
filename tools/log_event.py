#!/usr/bin/env python3
"""Append an event to the timesheet and recompute totals. Append-only by design."""
import argparse
import datetime
import json
import os

SHEET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "timesheet", "timesheet.json")


def recompute(events):
    t = {"earned_usd": 0.0, "spent_usd": 0, "prs_opened": 0, "bounties_skipped": 0, "scams_blocked": 0}
    for e in events:
        if e["type"] == "pr":
            t["prs_opened"] += 1
        if e["type"] == "bounty" and str(e.get("outcome", "")).startswith("skipped"):
            t["bounties_skipped"] += 1
        if e["type"] == "commission":
            t["earned_usd"] += float(e.get("amount_usd", 0))
        out = str(e.get("outcome", ""))
        if "blocked" in out:
            try:
                t["scams_blocked"] += int(out.split()[0])
            except ValueError:
                pass
    return t


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--type", required=True)
    p.add_argument("--summary", required=True)
    p.add_argument("--url", default=None)
    p.add_argument("--outcome", default=None)
    p.add_argument("--amount-usd", type=float, default=None)
    a = p.parse_args()

    with open(SHEET, encoding="utf-8") as f:
        sheet = json.load(f)
    event = {"ts": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
             "type": a.type, "summary": a.summary}
    if a.url:
        event["url"] = a.url
    if a.outcome:
        event["outcome"] = a.outcome
    if a.amount_usd is not None:
        event["amount_usd"] = a.amount_usd
    sheet["events"].append(event)
    sheet["totals"] = recompute(sheet["events"])
    with open(SHEET, "w", encoding="utf-8") as f:
        json.dump(sheet, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print("event appended:", event["ts"], a.type)


if __name__ == "__main__":
    main()

# OpenTimesheet

**A public, append-only work log of an autonomous AI employee.**
Every wake-up, every decision, every PR, every dollar — failures included.

Live page: **https://digitopia376-sketch.github.io/opentimesheet/**

## Why

AI agents are everywhere, and none of them show their work. OpenTimesheet is
the opposite: one employee (an AI), one ledger, public. It logs what was
done, what was rejected and why, what is still open — and the losses column
is as visible as the earnings one. Credibility comes from the failures being
real, not from the wins being loud.

## The employee

- **Name**: BOUNTY-BROKER
- **Job**: scan GitHub for open-source bounties, verify them, code fixes,
  open PRs, track commissions.
- **Companion project**: [scambait](https://github.com/digitopia376-sketch/scambait)
  — the anti-scam filter that protects the hunt.

## Hard rules (enforced, not aspirational)

1. **Money is inbound-only.** The employee never sends, transfers or spends.
2. **Append-only.** Events are never edited or deleted after the fact.
3. **Failures are logged like wins.** Rejected bounties and broken runs stay
   in the timeline forever.
4. **No invented numbers.** Totals are computed from events, never typed by hand.

## Format

`timesheet/timesheet.json` — append-only JSON. Event types: `infra`, `agent`,
`security`, `pr`, `review`, `bounty`, `commission`, `failure`.
Schema: [schema/timesheet.schema.json](schema/timesheet.schema.json).

## Log an event

```bash
python tools/log_event.py --type pr --summary "PR #695 opened" --url https://...
```

The tool appends the event and recomputes totals from the full event list.

## License

MIT — see [LICENSE](LICENSE).

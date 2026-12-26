# B2B SaaS Pricing, Seat-Bucket Tax & Automation Multiplier Dataset (2026)

Open-source JSON dataset and zero-dependency CLI calculator documenting **hidden billing rules** across 16 popular project management and workflow automation platforms (`ClickUp`, `monday.com`, `Asana`, `Wrike`, `Notion`, `Linear`, `Basecamp`, `Smartsheet`, `Zapier`, `Make`, `n8n`, `Pabbly Connect`, and more).

Maintained by the **[Jovicode Work & Automation Lab](https://jovicode.com/)**.

---

## Why Headline "$/Seat" and "$/Month" Pages Mislead Engineering & Ops Teams

1. **The 5-Seat Bucket Tax (`monday.com` & `Asana`)**
   - `monday.com` enforces a 3-seat minimum and bills in fixed seat buckets (`3, 5, 10, 15, 20, 25, 30, 40, 50...`). A **6-person team** is billed for **10 seats** (a **66.7% seat surcharge**); an **11-person team** pays for **15 seats**.
   - `Asana` bills exact seats from `2–5` users, then jumps in 5-seat increments (`10, 15, 20, 25, 30`).
2. **Billing Unit Multipliers (`Zapier Tasks` vs `Make Operations` vs `n8n Executions`)**
   - Running **1 multi-step workflow (8 action steps) 2,500 times/month** consumes:
     - **Zapier**: `20,000 Action Tasks` (~$189/mo annual)
     - **Make**: `22,500 Operations` (~$29/mo annual)
     - **n8n Cloud**: `2,500 Executions` (~$20/mo annual — or ~$8/mo self-hosted on a Linux VPS)
   - Full walkthrough of the per-step Task rule: [Zapier pricing explained — why multi-step Zaps multiply your bill](https://jovicode.com/pricing/zapier-pricing/).
3. **Agency Seat Math (client guests, time tracking tiers)**
   - Agencies pay twice: seat buckets on internal staff, plus tier jumps for native time tracking and client guest access. Applied to real agency team sizes: [Best project management software for creative agencies](https://jovicode.com/best/best-project-management-software-for-creative-agencies/).

---

## Interactive Browser Calculators (No Login, 100% Client-Side)

If you want visual sliders, CSV/PNG exports, and live tier recommendations in your browser:

- **[Workflow Automation Cost Calculator (Zapier vs Make vs n8n)](https://jovicode.com/tools/automation-cost-calculator/)** — Translate monthly runs × steps into one apples-to-apples monthly invoice.
- **[PM Software Seat-Tax & True Cost Calculator](https://jovicode.com/tools/pm-software-cost-calculator/)** — Model exact team headcounts (`6`, `11`, `26` users) with Gantt & time-tracking tier gates.
- **[Free Online Gantt Chart Maker (Instant PNG / SVG / CSV)](https://jovicode.com/tools/gantt-chart-maker/)** — Zero-account roadmap builder for client decks.
- **[RACI Matrix Generator & Governance Rule Validator](https://jovicode.com/tools/raci-chart-generator/)** — Real-time check for split accountability (`>1 Accountable` per deliverable).
- **[Cron Expression Generator & Timezone Next-Run Simulator](https://jovicode.com/tools/cron-expression-generator/)** — Validate 5-field schedules across UTC and US timezones.
- **[Agency Utilization & Profitability Calculator](https://jovicode.com/tools/agency-utilization-calculator/)** — Break-even billable utilization, true cost per billable hour, and the rate needed for a 20–30% margin.

👉 **Browse all free tools: [jovicode.com/tools](https://jovicode.com/tools/)**

---

## Quick Start (Python CLI)

No third-party packages required (Python 3.10+):

```bash
python calc_invoice.py --users 11 --runs 2500 --steps 8
```

Sample output:

```text
=== PM Software True Monthly Bill (11 Active Users) ===
  ClickUp Core (Annual)              | $  99.00/mo ($ 1188.00/yr) | 11 exact seats x $9
  ClickUp Business (Annual)          | $ 187.00/mo ($ 2244.00/yr) | 11 exact seats x $17 (incl. ClickUp Brain)
  monday.com Standard (Annual)       | $ 180.00/mo ($ 2160.00/yr) | Billed for 15-seat bucket x $12
  Asana Starter (Annual)             | $ 164.85/mo ($ 1978.20/yr) | Billed for 15-seat increment x $10.99
  Basecamp Flat Package (Annual)     | $  99.00/mo ($ 1188.00/yr) | Pro Plus $99 flat

=== Workflow Automation Monthly Bill (2,500 runs x 8 steps) ===
  Zapier Professional (Annual)       | $ 189.00/mo ($ 2268.00/yr) | 20,000 action tasks/mo
  Make Core/Pro (Annual)             | $  29.00/mo ($  348.00/yr) | 22,500 operations/mo (incl. trigger)
  n8n Cloud (Annual)                 | $  20.00/mo ($  240.00/yr) | 2,500 full workflow executions/mo
  n8n Self-Hosted (Community VPS)    | $   8.00/mo ($   96.00/yr) | 2,500 executions on ~$8/mo Linux VPS
```

---

## Structured JSON Dataset

See [`dataset/saas_billing_rules_2026.json`](dataset/saas_billing_rules_2026.json) for machine-readable tier pricing, free-plan limits, seat-increment rules, and contract gotchas across all 16 platforms.

For full side-by-side audits and evaluation methodology, see **[How Jovicode Evaluates Software](https://jovicode.com/how-we-evaluate/)**.

## License

MIT License. Free to use in internal procurement models, scripts, and research with attribution.

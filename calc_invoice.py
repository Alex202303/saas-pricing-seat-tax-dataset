#!/usr/bin/env python3
"""
CLI SaaS Seat-Bucket & Workflow Automation Invoice Calculator.
Models hidden seat increments (monday.com, Asana) and per-step task multipliers (Zapier vs Make vs n8n).

Interactive browser UI: https://jovicode.com/tools/automation-cost-calculator/
"""
import argparse


def bucket_seats(users: int, buckets: list[int]) -> int:
    for b in buckets:
        if users <= b:
            return b
    return ((users + 9) // 10) * 10


def calc_pm(users: int) -> list[tuple[str, int, float, str]]:
    monday_billed = max(3, bucket_seats(users, [3, 5, 10, 15, 20, 25, 30, 40, 50]))
    asana_billed = users if 2 <= users <= 5 else max(2, bucket_seats(users, [10, 15, 20, 25, 30, 40, 50]))
    bc_cost = 29.0 if users <= 5 else 79.0 if users <= 10 else 99.0 if users <= 15 else 199.0
    bc_label = "Freelancer $29 flat" if users <= 5 else "Pro $79 flat" if users <= 10 else "Pro Plus $99 flat" if users <= 15 else "Pro Unlimited $199 flat"
    return [
        ("ClickUp Core (Annual)", users, users * 9.0, f"{users} exact seats x $9"),
        ("ClickUp Business (Annual)", users, users * 17.0, f"{users} exact seats x $17 (incl. ClickUp Brain)"),
        ("monday.com Standard (Annual)", monday_billed, monday_billed * 12.0, f"Billed for {monday_billed}-seat bucket x $12"),
        ("monday.com Pro (Annual)", monday_billed, monday_billed * 19.0, f"Billed for {monday_billed}-seat bucket x $19"),
        ("Asana Starter (Annual)", asana_billed, round(asana_billed * 10.99, 2), f"Billed for {asana_billed}-seat increment x $10.99"),
        ("Asana Advanced (Annual)", asana_billed, round(asana_billed * 24.99, 2), f"Billed for {asana_billed}-seat increment x $24.99"),
        ("Basecamp Flat Package (Annual)", users, bc_cost, bc_label),
    ]


def calc_automation(runs: int, steps: int) -> list[tuple[str, float, str]]:
    zapier_tasks = runs * steps
    make_ops = runs * (steps + 1)
    zap_price = 19.99 if zapier_tasks <= 750 else 49.0 if zapier_tasks <= 2000 else 69.0 if zapier_tasks <= 5000 else 103.5 if zapier_tasks <= 10000 else 189.0 if zapier_tasks <= 20000 else 289.0 if zapier_tasks <= 50000 else 489.0
    make_price = 0.0 if make_ops <= 1000 else 9.0 if make_ops <= 10000 else 16.0 if make_ops <= 20000 else 29.0 if make_ops <= 40000 else 59.0 if make_ops <= 80000 else 99.0
    n8n_cloud = 20.0 if runs <= 2500 else 50.0 if runs <= 10000 else 120.0
    return [
        ("Zapier Professional (Annual)", zap_price, f"{zapier_tasks:,} action tasks/mo"),
        ("Make Core/Pro (Annual)", make_price, f"{make_ops:,} operations/mo (incl. trigger)"),
        ("n8n Cloud (Annual)", n8n_cloud, f"{runs:,} full workflow executions/mo"),
        ("n8n Self-Hosted (Community VPS)", 8.0, f"{runs:,} executions on ~$8/mo Linux VPS"),
    ]


def main() -> None:
    ap = argparse.ArgumentParser(description="Calculate real B2B SaaS bills including seat buckets & step multipliers.")
    ap.add_argument("--users", type=int, default=11, help="Team headcount for PM software comparison")
    ap.add_argument("--runs", type=int, default=2500, help="Monthly workflow trigger runs")
    ap.add_argument("--steps", type=int, default=8, help="Action steps per workflow run")
    args = ap.parse_args()

    print(f"\n=== PM Software True Monthly Bill ({args.users} Active Users) ===")
    for name, billed, cost, note in calc_pm(args.users):
        print(f"  {name:34s} | ${cost:7.2f}/mo (${cost*12:8.2f}/yr) | {note}")

    print(f"\n=== Workflow Automation Monthly Bill ({args.runs:,} runs x {args.steps} steps) ===")
    for name, cost, note in calc_automation(args.runs, args.steps):
        print(f"  {name:34s} | ${cost:7.2f}/mo (${cost*12:8.2f}/yr) | {note}")


if __name__ == "__main__":
    main()

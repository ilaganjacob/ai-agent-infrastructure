#!/usr/bin/env python3
"""
Example: setup a cron job for automated daily reports.

Usage:
  python3 scripts/setup-daily-report.py "Generate the daily sales report and deliver it via Telegram"
"""

import sys

def create_report_job(prompt: str, schedule: str = "0 9 * * 1-5"):
    """Create a recurring cron job from a prompt string."""
    # In production this runs: hermes cron create --schedule "$schedule" --prompt "$prompt"
    print(f"Schedule: {schedule}")
    print(f"Prompt:   {prompt}")
    print(f"Delivery: Telegram (auto)")

if __name__ == "__main__":
    prompt = sys.argv[1] if len(sys.argv) > 1 else "Run infrastructure health check and report status"
    create_report_job(prompt)

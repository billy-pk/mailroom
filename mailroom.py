from datetime import date, timedelta
from pathlib import Path


def count_total() -> int:
    return 0


def count_group(group: str) -> int:
    return 0


def count_since(run_date: str, days: int) -> int:
    end = date.fromisoformat(run_date)
    start = end - timedelta(days=days)
    text = Path("data/subscribers.csv").read_text(encoding="utf-8")
    count = 0
    for line in text.strip().split("\n"):
        fields = line.split(",")
        if fields[4] != "joined_on":
            joined_on = date.fromisoformat(fields[4])
            if joined_on >= start and joined_on <= end:
                count = count + 1
    return count


def next_send(run_date: str) -> str:
    return ""


def check_subject(issue_text: str) -> list[str]:
    return []


def check_issue(issue_text: str) -> list[str]:
    return []

import csv
import sys
from collections import Counter


def load_tickets(csv_path):
    """Read ticket rows from a UTF-8 CSV file."""
    with open(csv_path, mode="r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def calculate_metrics(tickets):
    """Compute weekly support KPIs from a list of ticket dicts."""
    total = len(tickets)
    if total == 0:
        return {
            "total": 0,
            "l1_resolved": 0,
            "l1_rate": 0.0,
            "avg_response_min": 0.0,
            "escalated_bugs": 0,
            "categories": [],
            "priorities": {},
        }

    l1_resolved = sum(
        1 for row in tickets if row["resolved_at_l1"].strip().lower() == "yes"
    )
    escalated_bugs = sum(
        1 for row in tickets if row["escalated_to_dev"].strip().lower() == "yes"
    )
    total_minutes = sum(int(row["response_minutes"]) for row in tickets)

    category_counts = Counter(row["category"].strip() for row in tickets)
    priority_counts = Counter(row["priority"].strip() for row in tickets)

    return {
        "total": total,
        "l1_resolved": l1_resolved,
        "l1_rate": round((l1_resolved / total) * 100, 1),
        "avg_response_min": round(total_minutes / total, 1),
        "escalated_bugs": escalated_bugs,
        "categories": category_counts.most_common(),
        "priorities": dict(priority_counts),
    }


def format_report(metrics):
    """Format calculated KPIs as a plain-text weekly report."""
    lines = [
        "Weekly Support Ticket Summary",
        "-----------------------------",
        f"Total tickets:         {metrics['total']}",
        f"L1 resolution rate:    {metrics['l1_rate']}% ({metrics['l1_resolved']}/{metrics['total']})",
        f"Avg first response:    {metrics['avg_response_min']} min",
        f"Escalated to dev:      {metrics['escalated_bugs']}",
        "",
        "Top ticket categories:",
    ]
    for category, count in metrics["categories"]:
        lines.append(f"  - {category:<18} {count}")
    return "\n".join(lines)


def main():
    csv_path = sys.argv[1] if len(sys.argv) > 1 else "data/weekly_tickets.csv"
    tickets = load_tickets(csv_path)
    metrics = calculate_metrics(tickets)
    print(format_report(metrics))


if __name__ == "__main__":
    main()

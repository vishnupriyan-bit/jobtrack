from datetime import date, timedelta
from pathlib import Path
import argparse
import sqlite3

DB_PATH = Path(__file__).resolve().parent / "jobs.db"
STATUS_CHOICES = ("applied", "interview", "offer", "rejected")


def create_table(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            link TEXT,
            date_applied TEXT,
            status TEXT DEFAULT 'applied'
        )
    """)
    conn.commit()


def parse_args():
    parser = argparse.ArgumentParser(description="Track job applications.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a job application")
    add_parser.add_argument("company", help="Company name")
    add_parser.add_argument("role", help="Role or job title")
    add_parser.add_argument("link", nargs="?", default=None, help="Application URL")

    subparsers.add_parser("list", help="List job applications")

    update_parser = subparsers.add_parser("update", help="Update application status")
    update_parser.add_argument("id", type=int, help="Application ID")
    update_parser.add_argument("status", choices=STATUS_CHOICES, help="New status")

    due_parser = subparsers.add_parser("due", help="List applications due for follow-up")
    due_parser.add_argument(
        "--days",
        type=int,
        default=7,
        help="Minimum age in days since date_applied (default: 7)",
    )

    return parser.parse_args()


def print_rows(rows):
    for row_id, company, role, link, date_applied, status in rows:
        link_part = f" | {link}" if link else ""
        print(f"[{row_id}] {company} - {role} ({status}, {date_applied}){link_part}")


def add_application(conn, company, role, link):
    today = date.today().isoformat()
    conn.execute(
        """
        INSERT INTO applications (company, role, link, date_applied)
        VALUES (?, ?, ?, ?)
        """,
        (company, role, link, today),
    )
    conn.commit()
    print(f"Added: {company} - {role} ({today})")


def list_applications(conn):
    rows = conn.execute(
        """
        SELECT id, company, role, link, date_applied, status
        FROM applications
        ORDER BY id DESC
        """
    ).fetchall()

    if not rows:
        print("No applications found.")
        return

    print_rows(rows)


def update_status(conn, app_id, status):
    cursor = conn.execute(
        """
        UPDATE applications
        SET status = ?
        WHERE id = ?
        """,
        (status, app_id),
    )
    conn.commit()

    if cursor.rowcount == 0:
        print(f"No application found with id {app_id}.")
    else:
        print(f"Updated application {app_id} -> {status}")


def list_due(conn, days):
    cutoff = (date.today() - timedelta(days=days)).isoformat()
    rows = conn.execute(
        """
        SELECT id, company, role, link, date_applied, status
        FROM applications
        WHERE status = 'applied' AND date_applied <= ?
        ORDER BY date_applied ASC, id ASC
        """,
        (cutoff,),
    ).fetchall()

    if not rows:
        print(f"No applications due for follow-up ({days} or more days old).")
        return

    print_rows(rows)


def main():
    conn = sqlite3.connect(DB_PATH)
    try:
        create_table(conn)
        args = parse_args()

        if args.command == "add":
            add_application(conn, args.company, args.role, args.link)
        elif args.command == "list":
            list_applications(conn)
        elif args.command == "update":
            update_status(conn, args.id, args.status)
        elif args.command == "due":
            list_due(conn, args.days)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
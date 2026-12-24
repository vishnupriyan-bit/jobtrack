JOBTRACK
========

JobTrack is a small Python script I wrote to keep track of job applications
in a local SQLite database (jobs.db). It saves the company, role, optional
link, date applied, and status (defaulting to applied), lets you change
statuses to interview, offer, or rejected, and shows applications that have
been sitting in applied for a week or more. I made it because I didn't want
another spreadsheet, and it gave me an excuse to wire up subcommands with
argparse and keep the SQL queries out of the CLI parsing.


HOW TO USE IT
-------------
Add an application:
  python3 jobtrack.py add "Acme" "Backend Engineer" "https://example.com/jobs/1"

List all applications:
  python3 jobtrack.py list

Update an application status:
  python3 jobtrack.py update 1 interview

List applications due for follow-up:
  python3 jobtrack.py due --days 7


WHAT I LEARNED
--------------
- Running jobtrack/jobtrack.py list from ~ came back empty even though I had
  already saved rows. sqlite3.connect("jobs.db") looks in whatever folder
  you're currently sitting in, so SQLite quietly made a blank ~/jobs.db
  instead of opening the one next to the script. I fixed it by building the
  path from Path(__file__).resolve().parent / "jobs.db".
- I also ran into indentation errors while editing the file and fixed them
  by hand.


NEXT STEPS
----------
- Add a delete command (or optional status filter on list) to clean up
  accidental entries and inspect specific pipeline stages.
- Add a small pytest suite using an in-memory SQLite connection to test add,
  update, and due boundary dates (<= cutoff).

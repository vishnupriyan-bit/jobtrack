JOBTRACK
========

JobTrack is a small Python CLI tool backed by SQLite (jobs.db) for tracking
job applications from the terminal. It records each company, role, optional
link, application date (YYYY-MM-DD), and status (defaulting to applied), lets
you update statuses through validated choices (applied, interview, offer,
rejected), and surfaces applications that still need a follow-up. I built it
to keep a lightweight, local application log without relying on a spreadsheet,
while practicing argparse, parameterized SQL, and clean function boundaries.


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
- What went wrong: Running "python3 jobtrack/jobtrack.py list" from "~"
  printed "No applications found." even though applications had already
  been saved.
- Why: sqlite3.connect("jobs.db") resolved relative to the current working
  directory instead of the script's folder, so SQLite quietly created a new,
  empty ~/jobs.db instead of opening the existing database next to jobtrack.py.
- How I fixed it: Anchored the database path to the script's directory using
  DB_PATH = Path(__file__).resolve().parent / "jobs.db" and passed DB_PATH
  into sqlite3.connect(...) inside main().
- Indentation discipline: Caught and fixed indentation errors in jobtrack.py,
  and verified syntax with python3 -m py_compile jobtrack.py.


NEXT STEPS
----------
- Add a delete command (or optional status filter on list) to clean up
  accidental entries and inspect specific pipeline stages.
- Add a small pytest suite using an in-memory SQLite connection to test add,
  update, and due boundary dates (<= cutoff).
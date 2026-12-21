# Campus Help Desk Lab

ICT foundations lab workspace containing a static help-desk demo, cleaned device records, SQLite queries, and a backup time estimator.

## Structure
- `index.html` & `style.css`: Local help-desk page (includes an intentional `missing-diagram.png` reference to demonstrate `404` responses).
- `devices_raw.csv` & `devices_clean.csv`: Raw and cleaned device inventory (`D203` duplicate/incomplete row resolved).
- `devices.db` & `queries.sql`: SQLite database and queries for repair checks, status counts, and individual assignments.
- `backup_estimator.py`: CLI script estimating backup hours with input validation.
- `screenshots/`: Evidence captures for `report.md`.

## How to Run
1. **Web server:** Run `python -m http.server 8000` in the repo root and open `http://localhost:8000`.
2. **SQLite:** Open `devices.db` in DB Browser for SQLite and run the queries from `queries.sql`.
3. **Backup estimator:** Run `python backup_estimator.py` in the terminal.
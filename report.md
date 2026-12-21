# ICT Lab Report — Campus Help Desk

## Task 1: Local Web Server & HTTP Verification
- Served `index.html` and `style.css` on `http://localhost:8000` (`python -m http.server 8000`).
- Verified `200` responses for core assets and an intentional `404` for `missing-diagram.png` in DevTools Network.
- Evidence:
  - ![Task 1 web page](screenshots/screenshot_TASK1.png)

## Task 2: CSV Cleaning, SQLite Import & Queries
- Cleaned `devices_raw.csv` into `devices_clean.csv`: trimmed extra spaces, standardized casing, and resolved the duplicate `D203` record by keeping the `Repair` entry.
- Imported `devices_clean.csv` into `devices.db` and validated three queries in `queries.sql` (devices needing repair, counts by status, and individual assignments).
- Evidence:
  - ![Cleaned devices CSV](screenshots/Screenshot_devices.clean.png)
  - ![SQL query 1](screenshots/task2_sqlqueries.png)
  - ![SQL query 2](screenshots/task2_sqlqueries2.png)
  - ![SQL query 3](screenshots/task2_sqlqueries3.png)

## Task 3: Backup Time Estimator (`backup_estimator.py`)
- Implemented `estimate_backup_hours()` using practical throughput (`0.85` efficiency factor) and `ValueError` input validation.
- Verified both a valid run (`500` GB at `120` Mbps -> `10.89` hours) and an invalid input (`abc` -> clean error message).
- Evidence:
  - ![Task 3 Python backup estimator](screenshots/task3_python.png)

## Task 4: Repository Hygiene & Git
- Added `.gitignore` and `README.md`, configured Git identity, and committed the workspace on `main` (`c8f70695c9e1d79a60defb2e014ea8f5ebca2abe`).
- Evidence:
  - ![Task 4 Git commit](screenshots/task4_gitcommit.png)

## Task 5: Cloud, Virtual Machine & Privacy Plan
- **Stay local:** Active editing in VS Code, `devices_raw.csv` staging, local SQLite work (`devices.db`), and quick `python -m http.server 8000` checks so draft changes stay fast and offline-capable.
- **Move to cloud (SaaS):** Versioned backup copies of `devices_clean.csv`, documentation, and the GitHub repository (`campus-help-desk`) for off-site recovery and easy sharing.
- **Run in a virtual machine (IaaS):** An isolated Linux VM for testing CLI tools, scripts, and package installs without risking the host OS or lab records.
- **Service models:**
  - Cloud file backup & docs: **SaaS** (or **IaaS** object storage if managing raw buckets directly).
  - GitHub repository hosting: **SaaS**.
  - Linux testing VM: **IaaS**.
- **Privacy & access control:** Only fictional lab data is used (no real passwords, tokens, or personal student/staff records). One fictional file was shared with view-only access and then revoked after review (simulated offline if no live cloud drive was used).

| Risk | Service Model | Mitigation |
| --- | --- | --- |
| Accidental public or over-shared link | SaaS | Default to private/view-only permissions, audit shares, and revoke access once review ends. |
| Stale, overwritten, or corrupted backup | SaaS / IaaS | Keep dated/versioned snapshots and verify `devices_clean.csv` + `devices.db` checksums periodically. |
| VM misconfiguration or exposed test service | IaaS | Keep the VM isolated from production records, disable unneeded ports, and snapshot before major changes. |
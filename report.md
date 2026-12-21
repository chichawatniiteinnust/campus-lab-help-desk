# CS-117 Open-Ended Lab Report: Campus Computer Lab Help Desk

**Course:** CS-117 Introduction to ICT (Class 2K26-CS16)  
**Student:** Abdul Muiz Rao (`amuiz.bscs26seecs`)  

---

## 1. System Design and Rationale
To keep the solution reliable, lightweight, and easy for lab staff to maintain without complex server infrastructure, I designed a modular local-first help desk toolkit:
* **Web Portal (`index.html` + `style.css`):** A clean, static single-page portal served via Python's built-in HTTP server (`python -m http.server 8000`). Using static HTML/CSS avoids heavy frameworks and ensures fast loading on any lab PC.
* **Inventory Database (`devices_clean.csv` + `lab_devices.db`):** Structured CSV data imported into SQLite gives staff instant, offline SQL querying without needing a dedicated database server.
* **Backup Estimator (`backup_estimator.py`):** A command-line Python script using input validation loops, conditional logic, and a **low-space warning feature** (alerting staff when remaining storage after backup drops below a safe threshold).

---

## 2. Web Page & Browser Network Evidence (Task 1)
The help desk page runs locally at `http://localhost:8000` with an external stylesheet (`style.css`) and an intentionally broken image link (`missing-banner.png`) to test HTTP status codes:
* **`style.css` — HTTP 200 OK:** Successfully located and loaded by the server.
* **`missing-banner.png` — HTTP 404 Not Found:** Triggered intentionally because the file does not exist in the directory.

**Why a 404 does not mean the server is down:**  
An HTTP `404 Not Found` response proves the web server **is running and reachable**. The server successfully accepted the TCP connection, read the browser's HTTP GET request, searched its local folder for `missing-banner.png`, and actively sent back a valid HTTP status message stating that specific file path does not exist. If the server were down, the browser would show a connection refused or timeout error with no HTTP status code at all.

![Task 1 Network Evidence](images/task1_network.png)

---

## 3. Data Cleaning Decisions & SQL Query Results (Task 2)

### Data Cleaning Decisions (`devices_raw.csv` → `devices_clean.csv`)
1. **Extra Spaces:** Removed leading and trailing whitespace around `" desktop "` in row `D202` so exact string matching in SQL queries does not fail.
2. **Capitalization:** Standardized inconsistent casing (`desktop`, `active`, `printer`, `LAPTOP`) to **Title Case** (`Desktop`, `Active`, `Printer`, `Laptop`) for clean grouping and filtering.
3. **Missing Value:** Replaced the blank `status` field on the second printer with `Unknown` so there are no empty/NULL cells in the table.
4. **Duplicate ID:** Changed the second `D203` record to `D207` because `device_id` acts as a unique primary identifier for each hardware asset.

![Cleaned Database Table](images/task2_db.png)

### SQL Queries & Results (`queries.sql`)
1. **Which devices currently need repair?**
   ```sql
   SELECT * FROM devices WHERE status = 'Repair';
   ```
   *Result:* Returned 2 rows — `D203` (Printer, Lab A) and `D206` (Desktop, Bilal).
   ![Query 1 Result](images/task2_query1.png)

2. **How many devices of each type are in the inventory?**
   ```sql
   SELECT device_type, COUNT(*) AS total_count FROM devices GROUP BY device_type;
   ```
   *Result:* Desktop: `2`, Laptop: `2`, Printer: `2`, Router: `1`.
   ![Query 2 Result](images/task2_query2.png)

3. **Which devices are assigned to Lab A?**
   ```sql
   SELECT device_id, device_type, status FROM devices WHERE assigned_to = 'Lab A';
   ```
   *Result:* Returned 2 rows — `D203` (Printer, Repair) and `D207` (Printer, Unknown).
   ![Query 3 Result](images/task2_query3.png)

---

## 4. Python Backup Estimator Test Cases (Task 3)
The script `backup_estimator.py` calculates total backup size ($1\text{ GB} = 1024\text{ MB}$), transfer duration ($\text{time} = (\text{total MB} \times 8) \div \text{speed}$), validates against zero/negative inputs, and includes a **Low-Space Warning** feature.

| Test Case | Input Values | Predicted Result | Actual Result |
|---|---|---|---|
| **1. Normal Case** | Files: `2`, Sizes: `500 MB`, `500 MB`, Storage: `2 GB`, Speed: `100 Mbps` | Total: `1000.00 MB`, Available: `2048.00 MB`, Time: `80.00 s`, Fits: `Yes` | Total: `1000.00 MB`, Available: `2048.00 MB`, Time: `80.00 seconds`, `Backup FITS in the available storage.` |
| **2. Invalid Input** | Number of files: `-5`, then `0` | Both rejected with an error prompt asking to try again | Printed `Error: Value must be greater than 0. Try again.` for both `-5` and `0` |
| **3. Low-Space Case** | Files: `2`, Sizes: `1000 MB`, `1000 MB`, Storage: `2 GB` (`2048 MB`), Speed: `100 Mbps` | Total: `2000.00 MB`, Fits with minimal remaining space (`48 MB`), triggering low-space warning | Triggers low-space warning alert when remaining storage falls below the safe threshold |

![Task 3 Terminal Output](images/task3_terminal.png)

---

## 5. Cloud and Virtual Machine Plan (Task 5)

### Environment & Service Model Recommendations
* **Live Help Desk Page & Active SQLite Database → Local (Lab PC / Intranet):** Keeping active lab operations local guarantees zero downtime during internet outages and keeps internal lab records off public networks.
* **Backup Copy of Device Records (`devices_clean.csv`) → Cloud Storage (Google Drive) — SaaS (Software as a Service):** Provides automatic off-site backup, version history, and granular access control without managing storage servers. (Code is also backed up on **GitHub**, which provides **SaaS/PaaS** repository hosting.)
* **Testing Linux Tools Safely → Virtual Machine (VirtualBox locally or Cloud VM via IaaS — Infrastructure as a Service):** A VM isolates experimental Linux commands and packages from the host lab OS, allowing instant rollbacks via snapshots.

### Cloud Access Verification
Uploaded a fictional device record file to Google Drive, shared **view-only** access with a test account (`raomuiz5@gmail.com`), and immediately revoked access back to **Restricted**.

![Task 5 Cloud Access Control](images/task5_drive_share.png)

### Security Risks & Mitigation Table

| Risk | Mitigation Strategy |
|---|---|
| **1. Unauthorized Data Exposure** (Accidental "Anyone with the link" sharing on cloud storage) | Keep default access set to **Restricted**, grant **View-only** permissions to specific verified emails only, and remove access immediately after review. |
| **2. Account Compromise** (Weak or reused passwords on GitHub or Google Drive) | Enable **Two-Factor Authentication (2FA)** on all accounts and strictly use fictional data (never upload real passwords or student records). |
| **3. VM Corruption or Accidental Deletion** (Breaking system files while testing Linux tools) | Create a clean **VM Snapshot** before running unfamiliar commands so the environment can be restored in seconds. |

---

## 6. Problem Faced, Solution, and Future Improvement
* **Problem Faced:** When creating my feature branch in Git (`git checkout -b feature-low-space-warning`), Git returned `fatal: a branch named 'feature-low-space-warning' already exists`. Additionally, I needed to retrieve my work on a second computer after leaving the lab.
* **How I Solved It:** I checked existing branches and switched cleanly using `git checkout feature-low-space-warning`, pushed the branch to GitHub (`git push -u origin feature-low-space-warning`), merged it via a Pull Request, and later cloned the remote repository onto my personal laptop using `git clone`.
* **What I Would Improve:** I would connect the `index.html` front-end form directly to a lightweight Python backend (such as Flask) so student issue reports automatically append to the SQLite database instead of requiring manual entry.

# CODTECH Internship — Task 2: Port Scanner (Python)

## Project Overview
A beginner-friendly Python TCP port scanner that checks a small list of common ports or a user-selected range on **localhost only**. It reports ports that accept a TCP connection and displays the associated service name when available.

## Safety and Scope
- Restricted to `localhost`, `127.0.0.1`, and loopback only.
- The program rejects other targets.
- Custom scans are limited to 256 ports per run.
- Use only on your own computer and for learning.

## Requirements
- Python 3.8 or later
- No third-party packages required (uses Python standard library)

## How to Run
1. Install Python 3.
2. Open a terminal in this project folder.
3. Run:

   ```bash
   python port_scanner.py
   ```

4. Enter `localhost` or `127.0.0.1`.
5. Select common ports or a custom range.

## Example Output
```text
================================================
       LOCALHOST PORT SCANNER
================================================
Safety scope: this program scans your own computer only.
Enter target (localhost or 127.0.0.1): localhost

1. Scan common ports
2. Scan a small custom range (maximum 256 ports)
Choose 1 or 2: 1

[OPEN] Port  8080  Service: http-alt
Scan complete. Open TCP ports found: 1
Only localhost was scanned.
```
*Your output will differ depending on which services are running.*

## Project Details
- **Intern ID:** [Add your Intern ID]
- **Name:** [Add your full name]
- **Internship duration/weeks:** [Add the required weeks]
- **Project:** Port Scanner (Python)
- **Scope:** Localhost TCP port checking for educational purposes

## Files
- `port_scanner.py` — source code
- `README.md` — setup, usage, and project overview
- `PROJECT_REPORT.md` — short project report

## GitHub Submission
Create a separate repository for this task. Extract the ZIP, then upload the files inside the folder (not the ZIP itself). Add your actual repository URL to your internship submission.

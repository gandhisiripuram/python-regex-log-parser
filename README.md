# Python Log File Analyzer for System Logs

## 1. Project Objective
This project is a Python-based utility designed to parse complex system logs (e.g., `syslog.log`), extract meaningful data, and generate structured, human-readable reports in CSV format. This was developed as the capstone project for the "Using Python to Interact with the Operating System" module of the Google IT Automation Certificate, demonstrating core skills in practical log analysis and data processing.

## 2. Key Technical Skills Demonstrated
- **File I/O:** Script reads and processes a source log file line-by-line.
- **Regular Expressions (Regex):** Utilizes complex regex patterns to accurately identify and capture specific data points from unstructured log entries (e.g., error messages, usernames for both INFO and ERROR events).
- **Data Structuring:** Employs Python dictionaries for efficient aggregation and counting of statistics. Specifically, it uses a nested dictionary to manage multiple stats per user.
- **Data Manipulation:** Leverages the `operator` module to sort the aggregated data based on predefined criteria (error count, username).
- **Structured Reporting:** Utilizes the `csv` module to generate two distinct, properly formatted reports with headers: one for error message frequency and another for per-user statistics.

## 3. How to Use This Script
1.  Ensure you have Python 3 installed.
2.  Clone this repository to your local machine:
    ```bash
    git clone https://github.com/your-username/Python-Log-Analyzer.git
    cd Python-Log-Analyzer
    ```
3.  Place a log file named `syslog.log` in the root of the project directory.
4.  Execute the script from the terminal:
    ```bash
    python3 log_analyzer.py
    ```
5.  Two output files, `error_message.csv` and `user_statistics.csv`, will be generated in the same directory.

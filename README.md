# 🔍 Python Log Analyzer

## 📌 Description

This project analyzes system log files to detect suspicious activity by identifying repeated failed login attempts.
It simulates a basic **SOC (Security Operations Center) workflow** used in real-world environments.

---

## ⚙️ Tools & Technologies

* Python
* Linux Terminal

---

## 🧠 How It Works

* Reads a log file (`sample.log`)
* Identifies failed login attempts
* Counts occurrences per user
* Flags users with multiple failed attempts as suspicious

---

## 🚀 Execution

Run the script:

```bash
python3 analyzer.py
```

---

## 📂 Project Structure

```
log-analyzer/
│── analyzer.py
│── sample.log
│── README.md
```

---

## 📸 Screenshots

### 1. Folder Structure

![Folder Structure](screenshots/folder.png)

### 2. Log File Content

![Log File](screenshots/log.png)

### 3. Python Script

![Code](screenshots/code.png)

### 4. Output

![Output](screenshots/output.png)

---

## 📊 Sample Output

```
Suspicious Activity Report:

User: admin | Failed Attempts: 2
User: root | Failed Attempts: 3
```

---

## 🔐 Security Insight

Repeated failed login attempts may indicate:

* Brute-force attack attempts
* Unauthorized access attempts

This project demonstrates how such patterns can be detected using simple log analysis.

---

## 📚 Learning Outcomes

* File handling in Python
* Pattern detection in logs
* Basic incident detection
* Understanding SOC-level monitoring concepts

---

## ⚠️ Disclaimer

This project was developed in a controlled lab environment for educational purposes only.

# AI-LAB-9
#  Student Log Analyzer System

##  Description
This project is a simple **Python-based Student Log Analyzer System** that reads student data from a CSV file, performs analysis, and generates a report. It checks:
- Underperforming students (marks < 12)
- Invalid email addresses using regex validation

The program then displays results in the terminal and saves them into a report file.

---

##  Tools & Technologies Used
- Python
- CSV Module
- Regular Expressions (re module)

---

##  Input Files
- `students.csv` → Contains student records (Name, Marks, Email)

---

##  Output Files
- `report.txt` → Generated report with analysis results

---

##  How to Run
1. Make sure Python is installed
2. Place `students.csv` in the same folder as the script
3. Run the program using:
   ```bash
   python student.py

import csv
import re


def isValidEmail(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)



inputFile = "students.csv"
outputFile = "report.txt"

underperformers = []
invalidEmails = []

print("\n======================================")
print("   STUDENT LOG ANALYZER SYSTEM")
print("======================================\n")

try:
    with open(inputFile, 'r') as file:
        reader = csv.reader(file)
        header = next(reader)  # Skip header

        for row in reader:
            name = row[0]
            marks = int(row[1])
            email = row[2]

            # Check marks
            if marks < 12:
                underperformers.append((name, marks))

            # Check email validity
            if not isValidEmail(email):
                invalidEmails.append((name, email))

    
    print(" Underperforming Students (Marks < 12):")
    print("--------------------------------------")
    if underperformers:
        for s in underperformers:
            print(f"Name: {s[0]:<10} | Marks: {s[1]}")
    else:
        print("No underperforming students found.")

    print("\n Invalid Email Addresses:")
    print("--------------------------------------")
    if invalidEmails:
        for s in invalidEmails:
            print(f"Name: {s[0]:<10} | Email: {s[1]}")
    else:
        print("All emails are valid.")

  
    with open(outputFile, 'w') as report:
        report.write("======================================\n")
        report.write("   STUDENT PERFORMANCE REPORT\n")
        report.write("======================================\n\n")

        report.write("Underperforming Students (Marks < 12):\n")
        report.write("--------------------------------------\n")
        if underperformers:
            for s in underperformers:
                report.write(f"Name: {s[0]:<10} | Marks: {s[1]}\n")
        else:
            report.write("No underperforming students found.\n")

        report.write("\nInvalid Email Addresses:\n")
        report.write("--------------------------------------\n")
        if invalidEmails:
            for s in invalidEmails:
                report.write(f"Name: {s[0]:<10} | Email: {s[1]}\n")
        else:
            report.write("All emails are valid.\n")

    print("\n======================================")
    print(" Report successfully generated!")
    print(" File saved as: report.txt")
    print("======================================\n")

except FileNotFoundError:
    print(" Error: students.csv file not found!")
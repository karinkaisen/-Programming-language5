import csv
import os
from datetime import date


def save_students():
    file_name = "grades.csv"

    if not os.path.exists(file_name) or os.path.getsize(file_name) == 0:
        with open(file_name, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["name", "grade"])

    number = int(input("Enter value of student :"))

    with open(file_name, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        for i in range(number):
            print("\n Student number  ", i + 1)
            name = input("Student name : ")
            grade = float(input(" Student score: "))

            writer.writerow([name, grade])

    print("\ the detail of student save as grades.csv ")


def calculate_average():
    total = 0
    count = 0

    with open("grades.csv", "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total += float(row["grade"])
            count += 1

    if count == 0:
        return None

    average = total / count
    return average


def save_report(average):
    today = date.today()

    with open("report.txt", "w", encoding="utf-8") as file:
        file.write("Class Grade Report\n")
        file.write("Date: " + str(today) + "\n")
        file.write("Average grade: " + str(round(average, 2)) + "\n")

    print("\n the report save as report.txt")


save_students()

average = calculate_average()

if average is not None:
    print("\n Avg of class:", round(average, 2))
    save_report(average)
else:
    print("\n No score ")
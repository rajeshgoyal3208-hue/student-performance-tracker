
import csv
import os
from charts import create_all_charts

FILE_NAME = "students.csv"



def add_record():
    print("\n--- Add Student Record ---")

    name = input("Student name: ").strip().title()
    subject = input("Subject name: ").strip().title()

    if not name or not subject:
        print("Name and subject cannot be empty.")
        return

    try:
        marks = float(input("Marks (0-100): "))

        if not 0 <= marks <= 100:
            print("Error: Marks must be between 0 and 100.")
            return

    except ValueError:
        print("Error: Enter a valid number.")
        return

    # Check for an existing record
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for record in reader:
                if (record["Name"].strip().casefold() == name.casefold()
                    and record["Subject"].strip().casefold() == subject.casefold()):
                    print("This student already has marks for this subject.")
                    return

    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(FILE_NAME) == 0:
            writer.writerow(["Name", "Subject", "Marks"])

        writer.writerow([name, subject, marks])

    print("Record added successfully!")



def view_records():
    print("\n--- All Student Records ---")

    if not os.path.exists(FILE_NAME):
        print("No records found. Add a record first.")
        return

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for record in reader:
            print(
                record["Name"],
                "|",
                record["Subject"],
                "|",
                record["Marks"]
            )


def calculate_average():
    print("\n--- Average Marks ---")

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        marks = [float(row["Marks"]) for row in reader]

    if len(marks) == 0:
        print("No marks available.")
        return

    average = sum(marks) / len(marks)

    print("Total subjects:", len(marks))
    print("Average marks:", round(average, 2))
    print("Percentage:", round(average, 2), "%")




def subject_analysis():
    print("\n--- Subject-wise Analysis ---")

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    subject_marks = {}

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                subject = row["Subject"].strip().title()
                marks = float(row["Marks"])

                if not subject or not 0 <= marks <= 100:
                    continue

                if subject not in subject_marks:
                    subject_marks[subject] = []

                subject_marks[subject].append(marks)

            except (ValueError, KeyError, TypeError):
                continue

    if not subject_marks:
        print("No valid records available.")
        return

    print("\nSubject       Average")
    print("---------------------")

    averages = {}

    for subject, marks in subject_marks.items():
        average = sum(marks) / len(marks)
        averages[subject] = average

        print(f"{subject:<14} {average:.2f}")

    strongest = max(averages, key=averages.get)
    weakest = min(averages, key=averages.get)

    print("\nStrongest subject:", strongest)
    print("Weakest subject:", weakest)


def highest_lowest_marks():
    print("\n--- Highest and Lowest Marks ---")

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    records = []

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                marks = float(row["Marks"])

                if 0 <= marks <= 100:
                    records.append({
                        "name": row["Name"],
                        "subject": row["Subject"],
                        "marks": marks
                    })

            except (ValueError, KeyError, TypeError):
                continue

    if not records:
        print("No valid marks found.")
        return

    highest = max(records, key=lambda record: record["marks"])
    lowest = min(records, key=lambda record: record["marks"])

    print(
        f"Highest: {highest['name']} - "
        f"{highest['subject']} - {highest['marks']}"
    )

    print(
        f"Lowest: {lowest['name']} - "
        f"{lowest['subject']} - {lowest['marks']}"
    )




def main():
    while True:
        print("\n==============================")
        print(" STUDENT PERFORMANCE TRACKER")
        print("==============================")
        print("1. Add student record")
        print("2. View all records")
        print("3. Calculate overall average")
        print("4. Exit")
        print("5. Subject-wise analysis")
        print("6. Highest and lowest marks")
        print("7. Generate performance charts")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_record()
        elif choice == "2":
            view_records()
        elif choice == "3":
            calculate_average()
        elif choice == "4":
            print("Thank you for using the tracker!")
            break
        elif choice == "5":
            subject_analysis()
        elif choice == "6":
            highest_lowest_marks()
        elif choice == "7":
            create_all_charts()
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()


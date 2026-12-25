
import pandas as pd
import matplotlib.pyplot as plt
import os

FILE_NAME = "students.csv"


def load_data():
    if not os.path.exists(FILE_NAME):
        print("No student data found.")
        return None

    try:
        data = pd.read_csv(FILE_NAME)

        required_columns = {"Name", "Subject", "Marks"}

        if not required_columns.issubset(data.columns):
            print("CSV file is missing required columns.")
            return None

        data["Name"] = data["Name"].astype(str).str.strip()
        data["Subject"] = data["Subject"].astype(str).str.strip()
        data["Marks"] = pd.to_numeric(data["Marks"], errors="coerce")

        data = data.dropna(subset=["Name", "Subject", "Marks"])
        data = data[
            (data["Name"] != "") &
            (data["Subject"] != "") &
            (data["Marks"].between(0, 100))
        ]

        if data.empty:
            print("No valid student records found.")
            return None

        return data

    except (OSError, pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        print("Could not read student data:", error)
        return None


def subject_chart(data):
    averages = data.groupby("Subject")["Marks"].mean()

    averages.plot(kind="bar", title="Average Marks by Subject")

    plt.xlabel("Subject")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig("subject_averages.png")
    plt.show()
    plt.close()


def student_chart(data):
    averages = data.groupby("Name")["Marks"].mean().sort_values(
        ascending=False
    )

    averages.plot(kind="bar", title="Average Marks by Student")

    plt.xlabel("Student")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig("student_comparison.png")
    plt.show()
    plt.close()


def grade_chart(data):
    # Group individual marks into percentage ranges
    bins = [-0.01, 39.99, 59.99, 79.99, 100]
    labels = ["Below 40", "40-59", "60-79", "80-100"]

    grade_groups = pd.cut(
        data["Marks"],
        bins=bins,
        labels=labels
    )

    counts = grade_groups.value_counts().sort_index()
    counts = counts[counts > 0]

    counts.plot(
        kind="pie",
        autopct="%1.1f%%",
        title="Distribution of Marks"
    )

    plt.ylabel("")
    plt.tight_layout()

    plt.savefig("marks_distribution.png")
    plt.show()
    plt.close()


def create_all_charts():
    data = load_data()

    if data is None:
        return

    print("\nCreating charts...")

    subject_chart(data)
    student_chart(data)
    grade_chart(data)

    print("\nAll charts created successfully!")
    print("Check your project folder for the PNG files.")


if __name__ == "__main__":
    create_all_charts()

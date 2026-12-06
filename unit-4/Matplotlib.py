"""Plot a student's marks over five months."""

import matplotlib.pyplot as plt


def main():
    students = {
        "rukhaam": [40, 60, 50, 80, 90],
        "faiz": [50, 70, 60, 90, 85],
        "areeb": [60, 80, 70, 95, 90]
    }
    subjects= ['Operating System', 'Data Structure', 'Database', 'Python', 'Java']

    for student,marks in students.items():
        plt.plot(subjects, marks, label=student)
        plt.title("Student Marks Over Five Months")
        plt.xlabel("Subjects")
        plt.ylabel("Marks")
        plt.legend()
        plt.show()

if __name__ == "__main__":
    main()

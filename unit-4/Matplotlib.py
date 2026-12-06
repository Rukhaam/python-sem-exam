"""Draw line plots for three students' marks across five subjects.

Definitions
    A line plot connects points in the order they are supplied. A series is a
    set of related values, here the marks for one student. A legend uses labels
    to identify the plotted lines.

Use cases
    Compare student profiles across the same subjects. Use a line plot for
    time trends when the x-axis contains ordered time periods.
"""

import matplotlib.pyplot as plt


def main():
    """Plot each student entry against the shared subject list."""
    students = {
        "rukhaam": [40, 60, 50, 80, 90],
        "faiz": [50, 70, 60, 90, 85],
        "areeb": [60, 80, 70, 95, 90]
    }
    subjects= ['Operating System', 'Data Structure', 'Database', 'Python', 'Java']

    # Each mark lines up with the subject at the same position in the list.
    for student,marks in students.items():
        plt.plot(subjects, marks, label=student)
        plt.title("Student Marks Over Five Months")
        plt.xlabel("Subjects")
        plt.ylabel("Marks")
        plt.legend()
        # Display the current plot before moving to the next student.
        plt.show()

if __name__ == "__main__":
    main()

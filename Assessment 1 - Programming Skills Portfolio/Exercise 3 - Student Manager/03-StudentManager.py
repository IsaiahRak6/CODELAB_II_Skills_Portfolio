import os
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

# In this 3rd and last exercise, the Student Manager System was programmed the same way as to how 
# exercises 1 and 2 were designed through Perplexity and as well as referencing from the online website 
# below:
# https://docs.python.org/3//library/tkinter.html.

# Folder locating the dataset that has the full details of the students within the "studentMarks.txt"
# file.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "student_dataset", "studentMarks.txt")

COURSEWORK_TOTAL = 60
EXAM_TOTAL = 100
OVERALL_TOTAL = COURSEWORK_TOTAL + EXAM_TOTAL


class StudentManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Manager System")
        self.root.geometry("1000x650")

        self.students = []
        self.load_students()

        self.create_menu()
        self.create_widgets()

# Menu bar containing all 8 options/menu items through the use of commands in the system that is located 
# in the top left corner of the window.
    def create_menu(self):
        menu_bar = tk.Menu(self.root)
        self.root.config(menu=menu_bar)

        student_menu = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Student Manager", menu=student_menu)

        student_menu.add_command(label="1. View all student records", command=self.view_all_students)
        student_menu.add_command(label="2. View individual student record", command=self.view_individual_student)
        student_menu.add_command(label="3. Show student with highest total score", command=self.show_highest_student)
        student_menu.add_command(label="4. Show student with lowest total score", command=self.show_lowest_student)
        student_menu.add_separator()
        student_menu.add_command(label="5. Sort student records", command=self.sort_students)
        student_menu.add_command(label="6. Add a student record", command=self.add_student)
        student_menu.add_command(label="7. Delete a student record", command=self.delete_student)
        student_menu.add_command(label="8. Update a student's record", command=self.update_student)
        student_menu.add_separator()

# "Exit" button to close the window.
        student_menu.add_command(label="Exit", command=self.root.destroy)


# The Student Manager System

# Main heading
    def create_widgets(self):
        header = ttk.Label(
            self.root,
            text="Student Manager System",
            font=("Arial", 18, "bold")
        )
        header.pack(pady=10)

        self.output_text = tk.Text(self.root, wrap="word", font=("Consolas", 11))
        self.output_text.pack(fill="both", expand=True, padx=15, pady=10)

        scrollbar = ttk.Scrollbar(self.output_text, command=self.output_text.yview)
        self.output_text.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

    def clear_output(self):
        self.output_text.delete("1.0", tk.END)

    def show_output(self, text):
        self.clear_output()
        self.output_text.insert(tk.END, text)

    def load_students(self):
        self.students = []

        if not os.path.exists(FILE_NAME):
            messagebox.showerror(
                "File Error",
                f"Could not find:\n{FILE_NAME}\n\nPlease create the file and try again."
            )
            return

        try:
            with open(FILE_NAME, "r", encoding="utf-8") as file:
                lines = file.readlines()

            if not lines:
                messagebox.showerror("File Error", "The student marks file is empty.")
                return

            try:
                expected_count = int(lines[0].strip())
            except ValueError:
                messagebox.showerror("File Error", "The first line must contain the number of students.")
                return

            for line in lines[1:]:
                line = line.strip()

                if not line:
                    continue

                parts = line.split(",")

                if len(parts) != 6:
                    messagebox.showerror(
                        "File Error",
                        f"Invalid student record:\n{line}\n\nEach record must contain 6 comma-separated values."
                    )
                    continue

                try:
                    student = {
                        "code": int(parts[0].strip()),
                        "name": parts[1].strip(),
                        "coursework1": int(parts[2].strip()),
                        "coursework2": int(parts[3].strip()),
                        "coursework3": int(parts[4].strip()),
                        "exam": int(parts[5].strip())
                    }

# Validating student codes as integers from 1000-9999, coursework marks from 0-20, and exam marks 
# from 0-100.
                    if not 1000 <= student["code"] <= 9999:
                        raise ValueError("Student code must be between 1000 and 9999.")

                    for mark_name in ["coursework1", "coursework2", "coursework3"]:
                        if not 0 <= student[mark_name] <= 20:
                            raise ValueError("Coursework marks must be between 0 and 20.")

                    if not 0 <= student["exam"] <= 100:
                        raise ValueError("Exam mark must be between 0 and 100.")

                    self.students.append(student)

                except ValueError as error:
                    messagebox.showerror(
                        "File Error",
                        f"Invalid data in record:\n{line}\n\n{error}"
                    )

            if len(self.students) != expected_count:
                messagebox.showwarning(
                    "File Warning",
                    f"The file states there are {expected_count} students, "
                    f"but {len(self.students)} valid records were loaded."
                )

        except OSError as error:
            messagebox.showerror("File Error", f"Could not read the file:\n{error}")

    def save_students(self):
        try:
            with open(FILE_NAME, "w", encoding="utf-8") as file:
                file.write(f"{len(self.students)}\n")

                for student in self.students:
                    file.write(
                        f"{student['code']},{student['name']},"
                        f"{student['coursework1']},{student['coursework2']},"
                        f"{student['coursework3']},{student['exam']}\n"
                    )

            messagebox.showinfo("Saved", "Student records have been saved successfully.")

        except OSError as error:
            messagebox.showerror("Save Error", f"Could not save the file:\n{error}")

    def calculate_total_coursework(self, student):
        return (
            student["coursework1"]
            + student["coursework2"]
            + student["coursework3"]
        )

    def calculate_overall_percentage(self, student):
        total_coursework = self.calculate_total_coursework(student)
        total_marks = total_coursework + student["exam"]

        return (total_marks / OVERALL_TOTAL) * 100

    def calculate_grade(self, percentage):
        if percentage >= 70:
            return "A"
        elif percentage >= 60:
            return "B"
        elif percentage >= 50:
            return "C"
        elif percentage >= 40:
            return "D"
        else:
            return "F"

# Menu Item 1. Viewing all student records - displays their name, ID number, total coursework mark, exam mark,
# overall percentage, and grade. Lastly, it also shows the total number of students and the average percentage
# of all the records at the buttom end.
    def format_student_record(self, student):
        total_coursework = self.calculate_total_coursework(student)
        percentage = self.calculate_overall_percentage(student)
        grade = self.calculate_grade(percentage)

# Outputting the details and information of each student.
        return (
            f"Student Name: {student['name']}\n"
            f"Student Number: {student['code']}\n"
            f"Total Coursework Mark: {total_coursework}/60\n"
            f"Exam Mark: {student['exam']}/100\n"
            f"Overall Percentage: {percentage:.2f}%\n"
            f"Student Grade: {grade}\n"
        )

    def format_all_students(self, student_list):
        if not student_list:
            return "No student records are available."

        output = "STUDENT RECORDS\n"
        output += "=" * 60 + "\n\n"

        for student in student_list:
            output += self.format_student_record(student)
            output += "-" * 60 + "\n"

        average_percentage = sum(
            self.calculate_overall_percentage(student)
            for student in student_list
        ) / len(student_list)

        output += (
            f"CLASS SUMMARY\n"
            f"Number of students: {len(student_list)}\n"
            f"Average percentage mark: {average_percentage:.2f}%\n"
        )

        return output

    def view_all_students(self):
        self.show_output(self.format_all_students(self.students))

# Menu Item 2. Viewing an individual student record - an option to search the student by typing their name 
# or ID number.
    def find_student(self):
        search_value = simpledialog.askstring(
            "Find Student",
            "Enter a student name or student number:"
        )

        if not search_value:
            return None

        search_value = search_value.strip().lower()

        matches = []

        for student in self.students:
            if (
                search_value == str(student["code"])
                or search_value in student["name"].lower()
            ):
                matches.append(student)

        if not matches:
            messagebox.showerror("Not Found", "No matching student was found.")
            return None

        if len(matches) > 1:
            names = "\n".join(
                f"{student['code']} - {student['name']}"
                for student in matches
            )

            messagebox.showinfo(
                "Multiple Matches",
                f"More than one student matched:\n\n{names}\n\n"
                "Please search using the exact student number."
            )
            return None

        return matches[0]

    def view_individual_student(self):
        student = self.find_student()

        if student:
            self.show_output(
                "INDIVIDUAL STUDENT RECORD\n"
                + "=" * 60 + "\n\n"
                + self.format_student_record(student)
            )

# Menu Item 3. Showing the student who has the highest total score - uses max() with the overall percentage 
# calculation.
    def show_highest_student(self):
        if not self.students:
            messagebox.showerror("No Data", "There are no student records available.")
            return

        highest_student = max(
            self.students,
            key=self.calculate_overall_percentage
        )

        self.show_output(
            "STUDENT WITH HIGHEST OVERALL MARK\n"
            + "=" * 60 + "\n\n"
            + self.format_student_record(highest_student)
        )

# Menu Item 4. Showing the student who has the lowest total score - uses min() with the overall percentage 
# calculation.
    def show_lowest_student(self):
        if not self.students:
            messagebox.showerror("No Data", "There are no student records available.")
            return

        lowest_student = min(
            self.students,
            key=self.calculate_overall_percentage
        )

        self.show_output(
            "STUDENT WITH LOWEST OVERALL MARK\n"
            + "=" * 60 + "\n\n"
            + self.format_student_record(lowest_student)
        )

# Menu Item 5. Sorting the student records - an option that can be sorted by name, ID number, or overall 
# percentage by either in ascending or descending order.
    def sort_students(self):
        if not self.students:
            messagebox.showerror("No Data", "There are no student records available.")
            return

        sort_choice = simpledialog.askstring(
            "Sort Students",
            "Sort by:\n"
            "1. Name\n"
            "2. Student number\n"
            "3. Overall percentage\n\n"
            "Enter 1, 2 or 3:"
        )

        if sort_choice not in ["1", "2", "3"]:
            messagebox.showerror("Invalid Choice", "Please enter 1, 2 or 3.")
            return

        order_choice = simpledialog.askstring(
            "Sort Order",
            "Sort order:\n"
            "1. Ascending\n"
            "2. Descending\n\n"
            "Enter 1 or 2:"
        )

        if order_choice not in ["1", "2"]:
            messagebox.showerror("Invalid Choice", "Please enter 1 or 2.")
            return

        reverse = order_choice == "2"

        if sort_choice == "1":
            sorted_students = sorted(
                self.students,
                key=lambda student: student["name"].lower(),
                reverse=reverse
            )
        elif sort_choice == "2":
            sorted_students = sorted(
                self.students,
                key=lambda student: student["code"],
                reverse=reverse
            )
        else:
            sorted_students = sorted(
                self.students,
                key=self.calculate_overall_percentage,
                reverse=reverse
            )

        self.show_output(self.format_all_students(sorted_students))

    def get_mark(self, prompt, minimum, maximum):
        while True:
            response = simpledialog.askstring(
                "Enter Mark",
                f"{prompt}\nEnter a whole number between {minimum} and {maximum}:"
            )

            if response is None:
                return None

            try:
                mark = int(response.strip())

                if minimum <= mark <= maximum:
                    return mark

                messagebox.showerror(
                    "Invalid Mark",
                    f"The mark must be between {minimum} and {maximum}."
                )

            except ValueError:
                messagebox.showerror("Invalid Mark", "Please enter a whole number.")

# Menu Item 6. Adding a new student record - validates the code and marks, then appends the record and saves
# the file.
    def add_student(self):
        while True:
            code_response = simpledialog.askstring(
                "Add Student",
                "Enter the student number (between 1000 and 9999):"
            )

            if code_response is None:
                return

            try:
                code = int(code_response.strip())

                if not 1000 <= code <= 9999:
                    messagebox.showerror("Invalid Code", "The student number must be between 1000 and 9999.")
                    continue

                if any(student["code"] == code for student in self.students):
                    messagebox.showerror("Duplicate Code", "A student with this number already exists.")
                    continue

                break

            except ValueError:
                messagebox.showerror("Invalid Code", "Please enter a whole number.")

        name = simpledialog.askstring("Add Student", "Enter the student's full name:")

        if not name or not name.strip():
            messagebox.showerror("Invalid Name", "The student name cannot be empty.")
            return

        coursework1 = self.get_mark("Coursework 1", 0, 20)
        if coursework1 is None:
            return

        coursework2 = self.get_mark("Coursework 2", 0, 20)
        if coursework2 is None:
            return

        coursework3 = self.get_mark("Coursework 3", 0, 20)
        if coursework3 is None:
            return

        exam = self.get_mark("Examination mark", 0, 100)
        if exam is None:
            return

        new_student = {
            "code": code,
            "name": name.strip(),
            "coursework1": coursework1,
            "coursework2": coursework2,
            "coursework3": coursework3,
            "exam": exam
        }

        self.students.append(new_student)
        self.save_students()

        self.show_output(
            "NEW STUDENT ADDED\n"
            + "=" * 60 + "\n\n"
            + self.format_student_record(new_student)
        )

# Menu Item 7. Deleting a student record - an option to delete a student record by asking for confirmation,
# removing them, and then saving the file.
    def delete_student(self):
        student = self.find_student()

        if not student:
            return

        confirm = messagebox.askyesno(
            "Delete Student",
            f"Are you sure you want to delete this student?\n\n"
            f"Student number: {student['code']}\n"
            f"Name: {student['name']}"
        )

        if confirm:
            self.students.remove(student)
            self.save_students()

            self.show_output(
                f"Student deleted:\n\n"
                f"Student number: {student['code']}\n"
                f"Name: {student['name']}"
            )

# Menu Item 8. Updating a student record - chooses which field to update, validates the replacement value, 
# and saves the file.
    def update_student(self):
        student = self.find_student()

        if not student:
            return

        update_choice = simpledialog.askstring(
            "Update Student",
            f"Updating: {student['name']} ({student['code']})\n\n"
            "Which item would you like to update?\n"
            "1. Student name\n"
            "2. Coursework 1\n"
            "3. Coursework 2\n"
            "4. Coursework 3\n"
            "5. Examination mark\n\n"
            "Enter 1, 2, 3, 4 or 5:"
        )

        if update_choice == "1":
            new_name = simpledialog.askstring(
                "Update Name",
                f"Current name: {student['name']}\nEnter the new name:"
            )

            if new_name and new_name.strip():
                student["name"] = new_name.strip()
            else:
                messagebox.showerror("Invalid Name", "The student name cannot be empty.")
                return

        elif update_choice == "2":
            new_mark = self.get_mark("Coursework 1", 0, 20)
            if new_mark is not None:
                student["coursework1"] = new_mark
            else:
                return

        elif update_choice == "3":
            new_mark = self.get_mark("Coursework 2", 0, 20)
            if new_mark is not None:
                student["coursework2"] = new_mark
            else:
                return

        elif update_choice == "4":
            new_mark = self.get_mark("Coursework 3", 0, 20)
            if new_mark is not None:
                student["coursework3"] = new_mark
            else:
                return

        elif update_choice == "5":
            new_mark = self.get_mark("Examination mark", 0, 100)
            if new_mark is not None:
                student["exam"] = new_mark
            else:
                return

        else:
            messagebox.showerror("Invalid Choice", "Please enter 1, 2, 3, 4 or 5.")
            return

        self.save_students()

        self.show_output(
            "UPDATED STUDENT RECORD\n"
            + "=" * 60 + "\n\n"
            + self.format_student_record(student)
        )


def main():
    root = tk.Tk()
    app = StudentManagerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
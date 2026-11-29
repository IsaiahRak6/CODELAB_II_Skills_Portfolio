import os
import random
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

# These 6 set of functions were added by generating the codes using the AI tool, Perplexity and also 
# referencing from the 2 online sources listed below:
# 1. https://docs.python.org/3/library/
# 2. https://tkdocs.com/pyref/

# 1. displayMenu - to return the difficulty menu text.
def displayMenu():
    """Display the difficulty-level menu."""
    return ("Difficulty Levels\n")

# 2. randomInt - to return a random integer within the selected range.
def randomInt(min_value, max_value):
    """Return a random integer between min_value and max_value, inclusive."""
    return random.randint(min_value, max_value)

# 3. decideOperation - to randomly return either the add or subtract operations.
def decideOperation():
    """Randomly choose '+' or '-' and return it as a character."""
    return random.choice(["+", "-"])

# 4. displayProblem - to format the math question.
def displayProblem(number1, operation, number2):
    """Return the text of the arithmetic problem."""
    return f"{number1} {operation} {number2} ="

# 5. isCorrect - to compare the entered answer with the expected answer.
def isCorrect(user_answer, correct_answer):
    """Check the user's answer and return True or False."""
    return user_answer == correct_answer

# 6. displayResults - to produce both the final score and grade.
def displayResults(score):
    """Return the final result message and grade."""
    grade = "F"

    if score > 90:
        grade = "A+"
    elif score > 80:
        grade = "A"
    elif score > 70:
        grade = "B"
    elif score > 60:
        grade = "C"
    elif score > 50:
        grade = "D"

    return f"Final Score: {score}/100.\nGrade: {grade}"


# The Maths Quiz GUI App

# The content and functionality codes of the GUI were also developed with the help of Perplexity and
# from the 2 online sources referenced above, but the alignment/sizes of the labels, buttons, fonts, and 
# background colors of the app were learned from previous lectures of this course.

class MathQuizApp:
    BACKGROUND = "#0246C4"
    BUTTON_BACKGROUND = "#001111"
    TOTAL_QUESTIONS = 10

    def __init__(self, root):
        self.root = root
        self.root.title("Maths Quiz")
        self.root.geometry("400x400")
        self.root.resizable(False, False)
        self.root.config(bg=self.BACKGROUND)

        self.score = 0
        self.question_number = 0
        self.attempts = 0
        self.correct_answer = 0
        self.current_problem = ""
        self.difficulty_name = ""

# Adding "mathquiz_bg.jpg" as a background image for the app.
        self.create_background("mathquiz_bg.jpg")
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        self.create_background(os.path.join(BASE_DIR, "mathquiz_bg.jpg"))
        self.create_menu_screen()

    def create_background(self, image_path):
        """Load the image, resize it to the window, and place it behind everything."""
        try:
            image = Image.open(image_path).resize((400, 400), Image.LANCZOS)
            self.bg_image = ImageTk.PhotoImage(image)
            self.bg_label = tk.Label(self.root, image=self.bg_image)
            self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
            self.bg_label.lower()
        except (FileNotFoundError, OSError):
            self.bg_label = None

    def clear_window(self):
        """Remove all widgets except the background image."""
        for widget in self.root.winfo_children():
            if widget is not self.bg_label:
                widget.destroy()

# The Menu page consisting of a heading, text labels, and buttons to select a difficulty.

    def create_menu_screen(self):
        """Display the menu with clickable difficulty buttons."""
        self.clear_window()

# Heading labeled "Maths Quiz".
        tk.Label(
            self.root,
            text="Maths Quiz",
            fg="black",
            font=("Tahoma", 30, "bold")
        ).pack(pady=(25, 20))

# Subheadings labeled "Select Difficulty" and also displaying the difficulty menu text.
        tk.Label(
            self.root,
            text="Select Difficulty:",
            fg="black",
            font=("Tahoma", 18)
        ).pack(pady=(0, 10))

        tk.Label(
            self.root,
            text=displayMenu(),
            fg="black",
            font=("Tahoma", 15)
        ).pack(pady=(0, 15))

# Button 1. Easy (colored in light green)
        tk.Button(
            self.root,
            text="Easy",
            fg="lightgreen",
            bg=self.BUTTON_BACKGROUND,
            font=("Tahoma", 13),
            width=14,
            command=lambda: self.start_quiz("1")
        ).pack(pady=6)

# Button 2. Moderate (colored in orange)
        tk.Button(
            self.root,
            text="Moderate",
            fg="orange",
            bg=self.BUTTON_BACKGROUND,
            font=("Tahoma", 13),
            width=14,
            command=lambda: self.start_quiz("2")
        ).pack(pady=6)

# Button 3. Advanced (colored in red)
        tk.Button(
            self.root,
            text="Advanced",
            fg="red",
            bg=self.BUTTON_BACKGROUND,
            font=("Tahoma", 13),
            width=14,
            command=lambda: self.start_quiz("3")
        ).pack(pady=6)

# Setting the number range and digits for each difficulty using if, elif, and else choices.

    def start_quiz(self, choice):
        """Set the number range and start a new quiz."""
        if choice == "1":
            self.min_value = 0
            self.max_value = 9
            self.difficulty_name = "Easy"

        elif choice == "2":
            self.min_value = 10
            self.max_value = 99
            self.difficulty_name = "Moderate"

        elif choice == "3":
            self.min_value = 1000
            self.max_value = 9999
            self.difficulty_name = "Advanced"

        else:
            return

        self.score = 0
        self.question_number = 0
        self.attempts = 0

        self.create_quiz_screen()
        self.next_question()

    def create_quiz_screen(self):
        """Create the question, answer, feedback, and score widgets."""
        self.clear_window()

        tk.Label(
            self.root,
            text="Maths Quiz",
            font=("Tahoma", 24, "bold"),
            fg="black",
        ).pack(pady=(15, 8))

        tk.Label(
            self.root,
            text=f"Difficulty: {self.difficulty_name}",
            font=("Tahoma", 12,),
            fg="black",
        ).pack(pady=(0, 8))

        self.question_label = tk.Label(
            self.root,
            text="",
            font=("Tahoma", 20),
            fg="black",
        )
        self.question_label.pack(pady=12)

        self.answer_entry = tk.Entry(
            self.root,
            font=("Tahoma", 16),
            width=12,
            justify="center"
        )
        self.answer_entry.pack(pady=8)

# "Enter" button being an alternative to click "Submit Answer".

        self.answer_entry.bind(
            "<Return>",
            lambda event: self.check_answer()
        )

        self.submit_button = tk.Button(
            self.root,
            text="Submit Answer",
            font=("Tahoma", 12),
            fg="lightgreen",
            bg=self.BUTTON_BACKGROUND,
            width=16,
            command=self.check_answer
        )
        self.submit_button.pack(pady=8)

        self.feedback_label = tk.Label(
            self.root,
            text="",
            font=("Tahoma", 11),
            fg="black",
            wraplength=370
        )
        self.feedback_label.pack(pady=8)

        self.score_label = tk.Label(
            self.root,
            text="Score: 0/100",
            font=("Tahoma", 12),
            fg="black",
        )
        self.score_label.pack(pady=5)

    def next_question(self):
        """Generate the next question or display the final results."""
        if self.question_number >= self.TOTAL_QUESTIONS:
            self.show_final_results()
            return

        self.attempts = 0
        self.question_number += 1

        number1 = randomInt(self.min_value, self.max_value)
        number2 = randomInt(self.min_value, self.max_value)
        operation = decideOperation()

# Subtraction questions allowing negative answers (integers).

        if operation == "+":
            self.correct_answer = number1 + number2
        else:
            self.correct_answer = number1 - number2

        self.current_problem = displayProblem(
            number1,
            operation,
            number2
        )

        self.question_label.config(
            text=(
                f"Question {self.question_number}/"
                f"{self.TOTAL_QUESTIONS}\n\n"
                f"{self.current_problem}"
            )
        )

        self.feedback_label.config(text="")
        self.answer_entry.delete(0, tk.END)
        self.answer_entry.focus_set()

    def check_answer(self):
        """Validate the answer and award points when appropriate."""
        user_input = self.answer_entry.get().strip()

        if not user_input:
            messagebox.showwarning(
                "Missing Answer",
                "Please enter an answer.",
                parent=self.root
            )
            self.answer_entry.focus_set()
            return

        try:
            user_answer = int(user_input)
        except ValueError:
            messagebox.showerror(
                "Invalid Answer",
                "Please enter an integer, such as 12, 0, or -5.",
                parent=self.root
            )
            self.answer_entry.select_range(0, tk.END)
            self.answer_entry.focus_set()
            return

# Blank or invalid input does not count as an attempt.

        self.attempts += 1

        if isCorrect(user_answer, self.correct_answer):
            points = 10 if self.attempts == 1 else 5
            self.score += points

            self.score_label.config(
                text=f"Score: {self.score}/100"
            )

            messagebox.showinfo(
                "Correct",
                f"Correct! You earned {points} points.",
                parent=self.root
            )

            self.next_question()

        elif self.attempts == 1:
            self.feedback_label.config(
                text="Incorrect. You have one more chance."
            )
            self.answer_entry.delete(0, tk.END)
            self.answer_entry.focus_set()

        else:
            messagebox.showinfo(
                "Incorrect",
                (
                    "Incorrect. No points for this question.\n\n"
                    f"{self.current_problem} {self.correct_answer}"
                ),
                parent=self.root
            )

            self.next_question()

    def show_final_results(self):
        """Show the final score and ask whether to play again."""
        result_message = displayResults(self.score)

        play_again = messagebox.askyesno(
            "Quiz Complete",
            result_message + "\n\nWould you like to play again?",
            parent=self.root
        )

        if play_again:
            self.create_menu_screen()
        else:
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = MathQuizApp(root)
    root.mainloop()
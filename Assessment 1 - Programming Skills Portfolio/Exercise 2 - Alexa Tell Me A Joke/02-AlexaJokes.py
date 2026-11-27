import os
import random
import tkinter as tk
from tkinter import messagebox

# The functionality codes for this exercise were included in the same way as to how the first exercise 
# was developed using Perplexity and also referencing from the two online sources below:
# 1. https://docs.python.org//3/library/tkinter.html
# 2. https://docs.python.org/release/3.10.15/library/tkinter.html

class Alexa:
    def __init__(self, root):
        self.root = root
        self.root.title("Alexa")
        self.root.geometry("650x420")
        self.root.resizable(False, False)

        self.jokes = self.load_jokes()

        self.current_setup = ""
        self.current_punchline = ""

        self.create_widgets()

    def get_resource_path(self, filename):
        base_path = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(base_path, "jokes_dataset", filename)

# 1. load_jokes - to read every line from the "randomJokes.txt" file that is located from the 
# "jokes_dataset" folder.
    def load_jokes(self):
        """Read jokes from jokes_dataset/randomJokes.txt."""
        file_path = self.get_resource_path("randomJokes.txt")

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                lines = [line.strip() for line in file if line.strip()]

            jokes = []

            for line in lines:
                if "?" in line:

# 2. line.split - to divide each joke into a setup and punchline at the first question mark,
# so that the punchline will not break the program.
                    setup, punchline = line.split("?", 1)
                    jokes.append((setup.strip() + "?", punchline.strip()))

            if not jokes:
                messagebox.showerror(
                    "File Error",
                    "No valid jokes were found in randomJokes.txt.\n"
                    "Each joke must contain a question mark."
                )
                self.root.destroy()

            return jokes

        except FileNotFoundError:
            messagebox.showerror(
                "File Not Found",
                f"Could not find:\n{file_path}"
            )
            self.root.destroy()
            return []


# The Alexa GUI App

# Heading labeled "Alexa".
    def create_widgets(self):
        title_label = tk.Label(
            self.root,
            text="Alexa",
            font=("Arial", 20, "bold"),
            fg="#000000"
        )
        title_label.pack(pady=(25, 15))

# Subheading displaying the text to click the "Alexa, Tell me a Joke" button and the setup for the joke.
        self.setup_label = tk.Label(
            self.root,
            text="Click 'Alexa, Tell me a Joke' to begin.",
            font=("Arial", 14),
            fg="#000000",
            wraplength=550,
            justify="center"
        )
        self.setup_label.pack(pady=20, padx=25)

# Subheading (in italicized and bold text) to display the punchline after clicking the "Show Punchline"
# button below the setup.
        self.punchline_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 14, "italic", "bold"),
            fg="#058B05",
            wraplength=550,
            justify="center"
        )
        self.punchline_label.pack(pady=(0, 25), padx=25)

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

# Button 1. Alexa, Tell me a Joke
        self.tell_joke_button = tk.Button(
            button_frame,
            text="Alexa, Tell me a Joke",
            font=("Arial", 12, "bold"),
            bg="#4CAF50",
            fg="white",
            width=20,
            height=2,
            command=self.show_random_joke
        )
        self.tell_joke_button.grid(row=0, column=0, padx=8)

# Button 2. Show Punchline
        self.punchline_button = tk.Button(
            button_frame,
            text="Show Punchline",
            font=("Arial", 12, "bold"),
            bg="#2196F3",
            fg="white",
            width=20,
            height=2,
            command=self.show_punchline
        )
        self.punchline_button.grid(row=0, column=1, padx=8)

# Button 3. Next Joke
        self.next_joke_button = tk.Button(
            button_frame,
            text="Next Joke",
            font=("Arial", 12, "bold"),
            bg="#FF9800",
            fg="white",
            width=20,
            height=2,
            command=self.show_random_joke
        )
        self.next_joke_button.grid(row=1, column=0, padx=8, pady=15)

# Button 4. Quit
        self.quit_button = tk.Button(
            button_frame,
            text="Quit",
            font=("Arial", 12, "bold"),
            bg="#F44336",
            fg="white",
            width=20,
            height=2,

# 3. self.root.destroy - to close the Tkinter window when clicking the "Quit" button.
            command=self.root.destroy
        )
        self.quit_button.grid(row=1, column=1, padx=8, pady=15)

# 4. show_random_joke - to select a joke and reset the punchline label by using random.choice.
    def show_random_joke(self):
        """Choose a random joke and show only its setup."""
        setup, punchline = random.choice(self.jokes)

        self.current_setup = setup
        self.current_punchline = punchline

        self.setup_label.config(text=self.current_setup)
        self.punchline_label.config(text="")

# 5. show_punchline - to display the punchline only after a joke has been selected.
    def show_punchline(self):
        """Display the punchline for the currently selected joke."""
        if not self.current_punchline:
            self.punchline_label.config(
                text="Please click 'Tell me a Joke' first."
            )
        else:
            self.punchline_label.config(text=self.current_punchline)


if __name__ == "__main__":
    import sys

    root = tk.Tk()
    app = Alexa(root)
    root.mainloop()
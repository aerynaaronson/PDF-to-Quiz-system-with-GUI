import tkinter as tk
from tkinter import messagebox
import random
import os
import json

class QuizLogic:
    """Handles the data loading and validation logic."""
    def __init__(self, filename="output.json"):
        self.filename = filename
        self.questions = self.load_questions()

    def load_questions(self):
        if not os.path.exists(self.filename):
            return None
        with open(self.filename, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return None

    def get_random_question(self):
        if not self.questions:
            return None
        return random.choice(self.questions)

    def check_answer(self, question_data, user_choice_label):
        options = question_data.get('options', [])
        correct_text = question_data.get('answer')
        
        if not correct_text:
            return False, "No correct answer stored in JSON.", ""

        # Find the label for the correct answer text
        correct_label = next((opt.get('label') for opt in options if opt.get('text') == correct_text), None)
        
        is_correct = (user_choice_label == correct_label)
        explanation = question_data.get('explanation', "No explanation available.")
        
        return is_correct, correct_label, explanation

class QuizGUI:
    """Handles the User Interface using Tkinter."""
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Question Quiz")
        
        # Fullscreen configuration
        self.root.attributes("-fullscreen", True)
        self.root.configure(bg="#2c3e50")
        
        self.logic = QuizLogic()
        if self.logic.questions is None:
            messagebox.showerror("Error", "Could not load questions. Please check output.json")
            self.root.destroy()
            return

        self.current_question = None
        self.setup_ui()
        self.next_question()

        # Bind Escape key to exit fullscreen/app
        self.root.bind("<Escape>", lambda e: self.root.destroy())

    def setup_ui(self):
        # Main Container
        self.main_frame = tk.Frame(self.root, bg="#2c3e50")
        self.main_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Question Label
        self.question_label = tk.Label(
            self.main_frame, 
            text="Loading...", 
            font=("Arial", 18, "bold"), 
            fg="white", 
            bg="#2c3e50", 
            wraplength=800, 
            justify="center"
        )
        self.question_label.pack(pady=40)

        # Options Container
        self.options_frame = tk.Frame(self.main_frame, bg="#2c3e50")
        self.options_frame.pack(pady=20)

        self.option_buttons = []
        for i in range(4):
            btn = tk.Button(
                self.options_frame, 
                text="", 
                font=("Arial", 14), 
                width=40, 
                command=lambda i=i: self.handle_answer(i)
            )
            btn.pack(pady=10)
            self.option_buttons.append(btn)

        # Explanation Area (Hidden by default)
        self.explanation_label = tk.Label(
            self.main_frame,
            text="",
            font=("Arial", 14),
            fg="#ecf0f1",
            bg="#2c3e50",
            wraplength=800,
            justify="center"
        )

        self.next_btn = tk.Button(
            self.main_frame,
            text="Next Question",
            font=("Arial", 12, "bold"),
            command=self.next_question
        )
    def next_question(self):
        # Hide explanation and next button
        self.explanation_label.pack_forget()
        self.next_btn.pack_forget()

        self.current_question = self.logic.get_random_question()
        if not self.current_question:
            return

        # Update Question Text
        q_text = self.current_question.get('question', 'No question text found')
        self.question_label.config(text=q_text)

        # Update Option Buttons
        options = self.current_question.get('options', [])
        for i in range(4):
            if i < len(options):
                opt = options[i]
                btn_text = f"{opt.get('label', '?')}: {opt.get('text', 'No text')}"
                self.option_buttons[i].config(text=btn_text, state="normal", bg="SystemButtonFace")
            else:
                self.option_buttons[i].config(text="", state="disabled")

    def handle_answer(self, index):
        options = self.current_question.get('options', [])
        selected_label = options[index].get('label')
        
        is_correct, correct_label, explanation = self.logic.check_answer(self.current_question, selected_label)

        # Disable all buttons to prevent multiple clicks
        for btn in self.option_buttons:
            btn.config(state="disabled")

        if is_correct:
            result_text = "✅ CORRECT!"
            self.option_buttons[index].config(bg="#2ecc71")
        else:
            result_text = f"❌ WRONG. Correct: {correct_label}"
            self.option_buttons[index].config(bg="#e74c3c")

        # Show explanation in the frame instead of a popup
        self.explanation_label.config(text=f"{result_text}\n\n{explanation}")
        self.explanation_label.pack(pady=20)
        self.next_btn.pack(pady=10)
if __name__ == "__main__":
    root = tk.Tk()
    app = QuizGUI(root)
    root.mainloop()
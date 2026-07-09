import tkinter as tk
from tkinter import messagebox

questions = [
    {
        "question": "What is the capital of India?",
        "options": ["Mumbai", "Chennai", "New Delhi", "Kolkata"],
        "answer": "New Delhi"
    },
    {
        "question": "Which language is used for Python programming?",
        "options": ["HTML", "Python", "CSS", "Java"],
        "answer": "Python"
    },
    {
        "question": "Which keyword is used to create a function?",
        "options": ["function", "define", "def", "fun"],
        "answer": "def"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "<!-- -->", "**"],
        "answer": "#"
    },
    {
        "question": "Which data type stores whole numbers?",
        "options": ["float", "string", "int", "list"],
        "answer": "int"
    }
]

score = 0
current = 0

def check_answer(answer):
    global score, current

    if answer == questions[current]["answer"]:
        score += 1

    current += 1

    if current < len(questions):
        load_question()
    else:
        messagebox.showinfo(
            "Quiz Completed",
            f"Your Score: {score}/{len(questions)}"
        )
        root.destroy()

def load_question():
    question_label.config(text=questions[current]["question"])

    for i in range(4):
        buttons[i].config(
            text=questions[current]["options"][i],
            command=lambda option=questions[current]["options"][i]: check_answer(option)
        )

root = tk.Tk()
root.title("Online Quiz System")
root.geometry("500x350")

question_label = tk.Label(
    root,
    text="",
    font=("Arial", 16),
    wraplength=450
)
question_label.pack(pady=20)

buttons = []

for i in range(4):
    btn = tk.Button(
        root,
        width=25,
        height=2,
        font=("Arial", 12)
    )
    btn.pack(pady=5)
    buttons.append(btn)

load_question()

root.mainloop()

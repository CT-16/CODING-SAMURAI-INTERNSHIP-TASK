import tkinter as tk
import random

# Generate random number
secret_number = random.randint(1, 100)

def check_guess():
    try:
        guess = int(entry.get())

        if guess < secret_number:
            result_label.config(text="Too Low! Try again.")
        elif guess > secret_number:
            result_label.config(text="Too High! Try again.")
        else:
            result_label.config(text="🎉 Correct! You guessed it!")
    except ValueError:
        result_label.config(text="Please enter a valid number.")

def reset_game():
    global secret_number
    secret_number = random.randint(1, 100)
    entry.delete(0, tk.END)
    result_label.config(text="Game reset! Guess a new number.")

# Create window
window = tk.Tk()
window.title("Number Guessing Game")
window.geometry("300x200")

# Widgets
title_label = tk.Label(window, text="Guess the Number (1–100)", font=("Arial", 12))
title_label.pack(pady=10)

entry = tk.Entry(window)
entry.pack()

guess_button = tk.Button(window, text="Guess", command=check_guess)
guess_button.pack(pady=5)

reset_button = tk.Button(window, text="Reset", command=reset_game)
reset_button.pack(pady=5)

result_label = tk.Label(window, text="")
result_label.pack(pady=10)

# Run app
window.mainloop()

import tkinter as tk
import random

def respond():
    responses = ["rock", "paper", "scissors"]
    f = random.randint(1,3)
    if entry.lower() == responses[f]:
        output.insert(tk.END, f"{(responses[f]).capitalize()} was entered by both players. \n It is a tie.")
    elif (entry.lower() == "paper" and responses[f] == "rock") or \
        (entry.lower() == "rock" and responses[f] == "scissors") or \
        (entry.lower() == "scissors" and responses[f] == "paper"):
        output.insert(tk.END, f"Your answer of {entry.capitalize()} beat the computer's answer of {(responses[f]).capitalize()}! \n You win!")
    else:
        output.insert(tk.END, f"Your answer of {entry.capitalize()} was beaten by the computer's answer of {(responses[f]).capitalize()}. \n You lose.")

          

window = tk.Tk()
window.geometry("400x400")
window.title("Rock Paper Scissor Game")

label = tk.Label(window, text = "Enter your answer below:", fg = "blue", bg = "yellow")
label.pack(pady = 10)

entry = tk.Entry(window)
entry.pack()

button = tk.Button(window, text = "Enter", fg = "blue", bg = "yellow", command = respond)
button.pack(pady = 10)

output = tk.Label(window)
output.pack()

window.mainloop()
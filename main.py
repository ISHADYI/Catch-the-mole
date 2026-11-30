import tkinter as tk
import random
from pathlib import Path

root = tk.Tk()
root.title("Поймай крота")
root.geometry("600x700")
root.configure(bg="#EAF4DB")
root.resizable(False, False)

folder = Path(__file__).resolve().parent / "images"
hole_img = tk.PhotoImage(file=folder / "hole.png")
mole_img = tk.PhotoImage(file=folder / "mole.png")

main_title = tk.Label(root, text="Поймай крота", font=("Arial", 24, "bold"), bg="#EAF4DB", fg="#36582D")
main_title.pack(pady=15)

score = 0
time_left = 30
record = 0
active_mole = -1
playing = False

score_label = tk.Label(root, text=f"Очки: {score}", font=("Arial", 14), bg="#EAF4DB")
score_label.pack()

time_label = tk.Label(root, text=f"Время: {time_left}", font=("Arial", 14), bg="#EAF4DB")
time_label.pack()

record_label = tk.Label(root, text=f"Рекорд: {record}", font=("Arial", 14), bg="#EAF4DB")
record_label.pack()

field = tk.Frame(root, bg="#91BF67")
field.pack(pady=15)
buttons = []

for i in range(9):
    button = tk.Button(field, image=hole_img, bd=0, bg="#91BF67", command=lambda index=i: catch_mole(index))
    button.grid(row=i // 3, column=i % 3, padx=4, pady=4)
    buttons.append(button)

def show_mole():
    global active_mole

    if not playing:
        return

    for button in buttons:
        button.config(image=hole_img)

    active_mole = random.randint(0, 8)
    buttons[active_mole].config(image=mole_img)

    root.after(600, show_mole)

def catch_mole(index):
    global score, active_mole

    if playing and index == active_mole:
        score += 1
        score_label.config(text=f"Очки: {score}")
        buttons[index].config(image=hole_img)
        active_mole = -1

def end_game():
    global playing, record, active_mole

    playing = False
    active_mole = -1

    for button in buttons:
        button.config(image=hole_img)

    if score > record:
        record = score
        record_label.config(text=f"Рекорд: {record}")

    status_label.config(text=f"Игра окончена! Очки: {score}")

    start_button.config(
        state="normal",
        text="Играть снова"
    )

def countdown():
    global time_left

    if not playing:
        return

    time_left -= 1

    time_label.config(text=f"Время: {time_left}")

    if time_left > 0:
        root.after(1000, countdown)
    else:
        end_game()

def start_game():
    global score, time_left, playing

    if playing:
        return

    score = 0
    time_left = 30
    playing = True

    score_label.config(text="Очки: 0")
    time_label.config(text="Время: 30")

    status_label.config(text="Лови крота!")
    start_button.config(state="disabled")

    show_mole()
    root.after(1000, countdown)

status_label = tk.Label(
    root,
    text="Нажми кнопку, чтобы начать",
    font=("Arial", 12),
    bg="#EAF4DB"
)
status_label.pack()

start_button = tk.Button(
    root,
    text="Начать игру",
    font=("Arial", 14, "bold"),
    bg="#F5C75C",
    fg="#654A24",
    command=start_game,
    width=24
)
start_button.pack(pady=10)

root.mainloop()
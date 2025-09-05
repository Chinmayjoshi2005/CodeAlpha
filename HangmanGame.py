import tkinter as tk
import random

# Words
words = [
    "python", "apple", "hangman", "computer", "keyboard",
    "science", "laptop", "bottle", "school", "friend"
]
word = random.choice(words)
guessed = []
wrong_guesses = 0
max_guesses = 5

score = 0
hint_used = False

root = tk.Tk()
root.title("Hangman Game")

canvas = tk.Canvas(root, width=600, height=450, bg="black")
canvas.grid(row=0, column=0, columnspan=13)

# Rope length tracker
rope_length = 150

# Draw hearts for lives
def draw_hearts():
    canvas.delete("hearts")
    x_start = 400
    y_start = 40
    for i in range(max_guesses):
        color = "red" if i >= wrong_guesses else "grey"
        canvas.create_text(x_start + i*30, y_start, text="♥", fill=color, font=("Arial", 20, "bold"), tags="hearts")

# Draw setup
def draw_setup():
    global rope_length
    canvas.delete("all")

    # Title banner
    canvas.create_rectangle(50, 10, 350, 50, outline="white")
    canvas.create_text(200, 30, text="HANGMAN GAME", fill="white", font=("Arial", 14, "bold"))

    # Gallows
    canvas.create_line(100, 350, 100, 50, fill="white", width=3)   # pole
    canvas.create_line(100, 50, 250, 50, fill="white", width=3)    # top bar
    canvas.create_line(250, 50, 250, 50 + rope_length, fill="white", width=3, tags="rope")  # rope

    # Stool
    canvas.create_rectangle(230, 350, 270, 330, outline="white", tags="stool")

    # Draw hearts
    draw_hearts()

    # Draw noose
    draw_character(250, show_noose=True)

    # Rules box
    canvas.create_rectangle(400, 80, 570, 250, outline="white")
    canvas.create_text(485, 100, text="RULES:", fill="white", font=("Arial", 12, "bold"))
    rules_text = (
        "1. You have 5 lives\n"
        "2. You can use the Hint only once\n"
        "3. +10 points per correct\n"
        "4. -5 points per wrong guess"
    )
    canvas.create_text(485, 170, text=rules_text, fill="white", font=("Arial", 10))

    # Man on stool
    draw_character(200)

def draw_character(y, offset_x=0, arms_up=False, arms_distance=30, legs_distance=20, show_noose=True, shake_offset=0):
    canvas.delete("man")
    if show_noose:
        canvas.create_oval(225+offset_x+shake_offset, y - 5, 275+offset_x+shake_offset, y + 45, outline="white", width=2, tags="man")    
    
    canvas.create_oval(230+offset_x+shake_offset, y, 270+offset_x+shake_offset, y + 40, outline="white", width=2, tags="man") # head
    canvas.create_line(250+offset_x+shake_offset, y + 40, 250+offset_x+shake_offset, y + 100, fill="white", width=2, tags="man") # body
    
    if arms_up:
        canvas.create_line(250+offset_x, y + 50, 220+offset_x, y + 30, fill="white", width=2, tags="man")
        canvas.create_line(250+offset_x, y + 50, 280+offset_x, y + 30, fill="white", width=2, tags="man")
    else:
        canvas.create_line(250+offset_x+shake_offset, y + 60, 250-arms_distance+offset_x+shake_offset, y + 80, fill="white", width=2, tags="man")
        canvas.create_line(250+offset_x+shake_offset, y + 60, 250+arms_distance+offset_x+shake_offset, y + 80, fill="white", width=2, tags="man")
    
    canvas.create_line(250+offset_x+shake_offset, y + 100, 250-legs_distance+offset_x+shake_offset, y + 140, fill="white", width=2, tags="man")
    canvas.create_line(250+offset_x+shake_offset, y + 100, 250+legs_distance+offset_x+shake_offset, y + 140, fill="white", width=2, tags="man")

# Rope tighten
def tighten_rope():
    global rope_length
    rope_length -= 10
    canvas.delete("rope")
    canvas.create_line(250, 50, 250, 50 + rope_length, fill="white", width=3, tags="rope")
    draw_character(50 + rope_length, show_noose=True)

# Word display
word_display = tk.StringVar()
word_display.set(" ".join(["_" for _ in word]))
label = tk.Label(root, textvariable=word_display, font=("Arial", 20))
label.grid(row=1, column=0, columnspan=13)

# Score display
score_var = tk.StringVar()
score_var.set(f"Score: {score}")
score_label = tk.Label(root, textvariable=score_var, font=("Arial", 14))
score_label.grid(row=2, column=0, columnspan=6, sticky="w")

# Hint button
hint_btn = tk.Button(root, text="HINT", width=8, command=lambda: use_hint())
hint_btn.grid(row=2, column=7, columnspan=6, sticky="e")

# Message
message = tk.StringVar()
msg_label = tk.Label(root, textvariable=message, font=("Arial", 14))
msg_label.grid(row=3, column=0, columnspan=13)

# Win dance
def cut_rope_and_dance():
    canvas.delete("rope")
    stool_top_y = 200
    jump_offsets = [0, -20]
    count = 0
    def dance():
        nonlocal count
        y_pos = stool_top_y + jump_offsets[count % 2]
        arms_up = (count % 2 == 1)
        draw_character(y_pos, arms_up=arms_up, show_noose=False)
        count += 1
        if count < 20:
            root.after(300, dance)
    dance()

# Game over shake
def shake_character():
    count = 0
    def animate():
        nonlocal count
        if count % 2 == 0:
            arms_distance, legs_distance = 40, 28
        else:
            arms_distance, legs_distance = 15, 8
        draw_character(50 + rope_length, show_noose=True, arms_distance=arms_distance, legs_distance=legs_distance)
        count += 1
        if count < 12:
            root.after(300, animate)
        else:
            draw_character(50 + rope_length, show_noose=True, arms_distance=30, legs_distance=20)
    animate()

# Guess check
def guess_letter(letter, btn=None):
    global wrong_guesses, score
    if btn: btn.config(state="disabled")

    if letter in word:
        guessed.append(letter)
        score += 10
        update_display()
        score_var.set(f"Score: {score}")
        if all(l in guessed for l in word):
            message.set("🎉 You Win! Word was: " + word)
            disable_all_buttons()
            cut_rope_and_dance()
    else:
        wrong_guesses += 1
        score -= 5
        tighten_rope()
        draw_hearts()
        score_var.set(f"Score: {score}")
        if wrong_guesses >= max_guesses:
            message.set("💀 Game Over! Word was: " + word)
            disable_all_buttons()
            shake_character()

def update_display():
    word_display.set(" ".join([l if l in guessed else "_" for l in word]))

def disable_all_buttons():
    for b in buttons:
        b.config(state="disabled")
    hint_btn.config(state="disabled")

# Hint
def use_hint():
    global hint_used
    if hint_used:
        message.set("❌ Hint already used!")
        return
    hint_used = True
    for l in word:
        if l not in guessed:
            guessed.append(l)
            break
    update_display()
    if all(l in guessed for l in word):
        message.set("🎉 You Win! Word was: " + word)
        disable_all_buttons()
        cut_rope_and_dance()

# Android-style keyboard
layout = [
    "QWERTYUIOP",
    "ASDFGHJKL",
    "ZXCVBNM"
]

buttons = []
row_start = 4
for r, row_letters in enumerate(layout):
    if r == 1:
        col_offset = 1
    elif r == 2:
        col_offset = 2
    else:
        col_offset = 0
    
    for c, letter in enumerate(row_letters):
        btn = tk.Button(root, text=letter, width=4)
        btn.config(command=lambda l=letter.lower(), b=btn: guess_letter(l, b))
        btn.grid(row=row_start + r, column=c + col_offset, padx=2, pady=5)
        buttons.append(btn)

# Draw setup
draw_setup()

root.mainloop()
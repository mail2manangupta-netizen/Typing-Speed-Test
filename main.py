from tkinter import *
from word_list import all_words
import random

window = Tk()
window.title("Typing Speed Test")
window.minsize(500, 400)

typed_words = []
wrong_words = []

time_left = 60

try:
    with open('high_score.txt', 'r') as file:
        high_score = int(file.read())
except:
    high_score = 0

def start():
    global random_word, timer, time_left

    typed_words.clear()
    wrong_words.clear()

    word_input.config(state="normal")
    word_input.delete(0, END)

    try:
        window.after_cancel(timer)
    except:
        pass

    time_left = 60

    random_word = random.choice(all_words)
    label.config(text=f"Time: {time_left}")
    word_label.config(text=random_word)
    word_input.focus()

    count_down()



def count_down():
    global time_left, timer, high_score

    if time_left > 0:
        label.config(text=f"Time: {time_left}")
        time_left -= 1
        timer = window.after(1000, count_down)
    else:
        label.config(text="Time's up!")
        total = len(typed_words) + len(wrong_words)

        if total > 0:
            accuracy = int((len(typed_words) / total) * 100)
        else:
            accuracy = 0

        wpm = int(len(typed_words) * (60 / 60))
        type_label.config(text=f"WPM: {wpm} | Accuracy: {accuracy}%")
        word_input.config(state="disabled")
        if wpm > high_score:
            high_score = wpm
            with open('high_score.txt', 'w') as file:
                file.write(str(high_score))

        high_score_label.config(text=f"High Score: {high_score}")

def clear_on_space(event):
    global random_word

    if time_left <= 0:
        return "break"

    typed = word_input.get()

    if typed == random_word:
        typed_words.append(typed)
        word_label.config(fg="green")
    else:
        wrong_words.append(typed)
        word_label.config(fg="red")

    random_word = random.choice(all_words)
    word_label.config(text=random_word)

    word_input.delete(0, END)
    return "break"

label = Label(window, text="Ready to test you typing speed?")
label.pack(pady=30)

start_btn = Button(window, text="Start", command=start)
start_btn.pack(pady=(0, 30))

word_label = Label(window, text="The words to be typed will appear here", font=('Arial', 20))
word_label.pack(pady=(0, 30))

word_input = Entry(window, width=20, justify="center")
word_input.pack(pady=(0, 30))
word_input.bind("<space>", clear_on_space)

type_label = Label(window, text="Type the words above ↑↑")
type_label.pack(pady=(0, 30))

high_score_label = Label(window, text=f"High Score: {high_score}")
high_score_label.pack()

window.mainloop()
import tkinter as tk
from tkinter import messagebox, simpledialog
import random

flashcards = [
    {"question": "Who is the last Prophet of Allah?", "answer": "Hazrat Muhammad SAWW"},
    {"question": "How many Surahs are in the Holy Quran?", "answer": "114 Surahs"},
    {"question": "What is the first pillar of Islam?", "answer": "Shahadah (Declaration of Faith)"},
    {"question": "In which month was the Quran revealed?", "answer": "Ramadan"},
    {"question": "How many times is Salah offered daily?", "answer": "5 times"},
    {"question": "Who was the first Caliph of Islam?", "answer": "Hazrat Abu Bakr Siddiq R.A"},
    {"question": "What is the capital of Pakistan?", "answer": "Islamabad"},
    {"question": "Who wrote the national anthem of Pakistan?", "answer": "Hafeez Jalandhari"},
    {"question": "What is the largest planet in our solar system?", "answer": "Jupiter"},
    {"question": "What is the chemical symbol for water?", "answer": "H2O"},
    {"question": "Who invented the telephone?", "answer": "Alexander Graham Bell"},
    {"question": "What is the powerhouse of the cell?", "answer": "Mitochondria"},
    {"question": "Who is the founder of Pakistan?", "answer": "Quaid-e-Azam Muhammad Ali Jinnah"},
]

current_index = [0]
showing_answer = [False]
score = [0]
wrong = [0]
attempted = [set()]

def update_card():
    showing_answer[0] = False
    q = flashcards[current_index[0]]
    card_label.config(text=q["question"], fg="#f0ece0", font=("Georgia", 15, "italic"))
    flip_btn.config(text="Show Answer ▼")
    counter_label.config(text=f"Card {current_index[0]+1} of {len(flashcards)}")
    status_label.config(text="")
    correct_btn.config(state="disabled")
    wrong_btn.config(state="disabled")

def flip_card():
    if not showing_answer[0]:
        q = flashcards[current_index[0]]
        card_label.config(text=q["answer"], fg="#c9a84c", font=("Georgia", 16, "bold"))
        flip_btn.config(text="Hide Answer ▲")
        showing_answer[0] = True
        correct_btn.config(state="normal")
        wrong_btn.config(state="normal")
    else:
        card_label.config(text=flashcards[current_index[0]]["question"],
                         fg="#f0ece0", font=("Georgia", 15, "italic"))
        flip_btn.config(text="Show Answer ▼")
        showing_answer[0] = False
        correct_btn.config(state="disabled")
        wrong_btn.config(state="disabled")

def go_next():
    if current_index[0] < len(flashcards) - 1:
        current_index[0] += 1
        update_card()
    else:
        total = len(attempted[0])
        messagebox.showinfo("Quiz Completed! 🎉",
            f"✔️ Correct: {score[0]}\n"
            f"✘ Wrong: {wrong[0]}\n"
            f"📊 Score: {score[0]}/{len(flashcards)}\n\n"
            f"{'Excellent! 🌟' if score[0] == len(flashcards) else 'Keep practicing! 💪'}")

def prev_card():
    if current_index[0] > 0:
        current_index[0] -= 1
        update_card()

def mark_correct():
    idx = current_index[0]
    if idx not in attempted[0]:
        score[0] += 1
        attempted[0].add(idx)
    score_label.config(text=f"✔️ {score[0]}  ✘ {wrong[0]}")
    status_label.config(text="✔️ Correct!", fg="#4caf50")
    correct_btn.config(state="disabled")
    wrong_btn.config(state="disabled")
    window.after(700, go_next)

def mark_wrong():
    idx = current_index[0]
    if idx not in attempted[0]:
        wrong[0] += 1
        attempted[0].add(idx)
    score_label.config(text=f"✔️ {score[0]}  ✘ {wrong[0]}")
    status_label.config(text="✘ Wrong!", fg="#e57373")
    correct_btn.config(state="disabled")
    wrong_btn.config(state="disabled")
    window.after(700, go_next)

def add_card():
    q = simpledialog.askstring("New Card", "Enter Question:")
    if q:
        a = simpledialog.askstring("New Card", "Enter Answer:")
        if a:
            flashcards.append({"question": q, "answer": a})
            counter_label.config(text=f"Card {current_index[0]+1} of {len(flashcards)}")
            messagebox.showinfo("Success ✅", "New flashcard added!")

def delete_card():
    if len(flashcards) == 1:
        messagebox.showwarning("Warning", "Cannot delete the last card!")
        return
    if messagebox.askyesno("Delete", "Delete this card?"):
        flashcards.pop(current_index[0])
        if current_index[0] >= len(flashcards):
            current_index[0] = len(flashcards) - 1
        update_card()

def shuffle_cards():
    random.shuffle(flashcards)
    current_index[0] = 0
    score[0] = 0
    wrong[0] = 0
    attempted[0] = set()
    score_label.config(text=f"✔️ 0  ✘ 0")
    update_card()
    messagebox.showinfo("Shuffled! 🔀", "Cards shuffled! Quiz restarted.")

def restart_quiz():
    current_index[0] = 0
    score[0] = 0
    wrong[0] = 0
    attempted[0] = set()
    score_label.config(text=f"✔️ 0  ✘ 0")
    update_card()

# Window
window = tk.Tk()
window.title("✦ Flashcard Quiz App")
window.geometry("700x600")
window.configure(bg="#0f0e11")
window.resizable(False, False)

# Title
tk.Label(window, text="✦ Flashcard Quiz App ✦",
         font=("Georgia", 20, "bold"), bg="#0f0e11", fg="#c9a84c").pack(pady=15)

# Top bar
top_frame = tk.Frame(window, bg="#0f0e11")
top_frame.pack(fill="x", padx=40)
score_label = tk.Label(top_frame, text="✔️ 0  ✘ 0",
                       font=("Georgia", 11), bg="#0f0e11", fg="#8a8490")
score_label.pack(side="left")
counter_label = tk.Label(top_frame, text=f"Card 1 of {len(flashcards)}",
                         font=("Georgia", 11), bg="#0f0e11", fg="#8a8490")
counter_label.pack(side="right")

# Card
card_frame = tk.Frame(window, bg="#1a1820", width=620, height=180)
card_frame.pack(pady=15, padx=40)
card_frame.pack_propagate(False)
card_label = tk.Label(card_frame, text="", font=("Georgia", 15, "italic"),
                      bg="#1a1820", fg="#f0ece0", wraplength=560, justify="center")
card_label.pack(expand=True)

# Status
status_label = tk.Label(window, text="", font=("Georgia", 12, "bold"), bg="#0f0e11")
status_label.pack()

# Flip
flip_btn = tk.Button(window, text="Show Answer ▼", font=("Georgia", 12),
                     bg="#c9a84c", fg="#0f0e11", relief="flat",
                     padx=20, pady=8, cursor="hand2", command=flip_card)
flip_btn.pack(pady=8)

# Correct / Wrong — disabled until answer shown
cw_frame = tk.Frame(window, bg="#0f0e11")
cw_frame.pack(pady=5)
correct_btn = tk.Button(cw_frame, text="✔️ Correct", font=("Georgia", 11),
                        bg="#2e7d32", fg="white", relief="flat", padx=15, pady=6,
                        cursor="hand2", command=mark_correct, state="disabled")
correct_btn.pack(side="left", padx=10)
wrong_btn = tk.Button(cw_frame, text="✘ Wrong", font=("Georgia", 11),
                      bg="#c62828", fg="white", relief="flat", padx=15, pady=6,
                      cursor="hand2", command=mark_wrong, state="disabled")
wrong_btn.pack(side="left", padx=10)

# Navigation
nav_frame = tk.Frame(window, bg="#0f0e11")
nav_frame.pack(pady=8)
tk.Button(nav_frame, text="◀️ Previous", font=("Georgia", 11),
          bg="#1a1820", fg="#f0ece0", relief="flat", padx=15, pady=6,
          cursor="hand2", command=prev_card).pack(side="left", padx=8)
tk.Button(nav_frame, text="Next ▶️", font=("Georgia", 11),
          bg="#1a1820", fg="#f0ece0", relief="flat", padx=15, pady=6,
          cursor="hand2", command=go_next).pack(side="left", padx=8)
tk.Button(nav_frame, text="🔀 Shuffle", font=("Georgia", 11),
          bg="#1a1820", fg="#f0ece0", relief="flat", padx=15, pady=6,
          cursor="hand2", command=shuffle_cards).pack(side="left", padx=8)
tk.Button(nav_frame, text="🔄 Restart", font=("Georgia", 11),
          bg="#1a1820", fg="#f0ece0", relief="flat", padx=15, pady=6,
          cursor="hand2", command=restart_quiz).pack(side="left", padx=8)

# Add / Delete
ad_frame = tk.Frame(window, bg="#0f0e11")
ad_frame.pack(pady=8)
tk.Button(ad_frame, text="＋ Add Card", font=("Georgia", 11),
          bg="#1a1820", fg="#c9a84c", relief="flat", padx=15, pady=6,
          cursor="hand2", command=add_card).pack(side="left", padx=10)
tk.Button(ad_frame, text="🗑️ Delete Card", font=("Georgia", 11),
          bg="#1a1820", fg="#e57373", relief="flat", padx=15, pady=6,
          cursor="hand2", command=delete_card).pack(side="left", padx=10)

update_card()
window.mainloop()

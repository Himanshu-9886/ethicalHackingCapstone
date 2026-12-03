
import tkinter as tk
import re

def toggle_password():
    if entry.cget("show") == "*":
        entry.config(show="")
        eye_btn.config(text="Hide")
    else:
        entry.config(show="*")
        eye_btn.config(text="Show")

def check_password():
    password = entry.get()

    if not password:
        result.config(text="Please enter a password", fg="orange")
        tips.config(text="")
        return

    score = 0

    if len(password) >= 8:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[^a-zA-Z0-9]", password):
        score += 1

    if score <= 2:
        result.config(text="WEAK PASSWORD", fg="red")
        tips.config(text="Tip: Use more characters and numbers.")
    elif score <= 4:
        result.config(text="MEDIUM PASSWORD", fg="orange")
        tips.config(text="Tip: Add uppercase letters and symbols.")
    else:
        result.config(text="STRONG PASSWORD", fg="green")
        tips.config(text="Great! Your password has good variety.")

root = tk.Tk()
root.title("Wi-Fi Password Security Checker")
root.geometry("500x430")
root.configure(bg="#101827")

tk.Label(
    root,
    text="WI-FI SECURITY CHECKER",
    font=("Arial", 19, "bold"),
    bg="#101827",
    fg="#00e5ff"
).pack(pady=30)

tk.Label(
    root,
    text="Enter your own Wi-Fi password:",
    bg="#101827",
    fg="white"
).pack(pady=10)

frame = tk.Frame(root, bg="#101827")
frame.pack()

entry = tk.Entry(
    frame,
    show="*",
    width=25,
    font=("Arial", 14)
)
entry.pack(side="left", padx=5)

eye_btn = tk.Button(
    frame,
    text="Show",
    command=toggle_password,
    bg="#00bcd4",
    fg="black"
)
eye_btn.pack(side="left")

tk.Button(
    root,
    text="CHECK SECURITY",
    command=check_password,
    bg="#00bcd4",
    fg="black",
    font=("Arial", 12, "bold")
).pack(pady=25)

result = tk.Label(
    root,
    text="Waiting for input...",
    bg="#101827",
    fg="white",
    font=("Arial", 16, "bold")
)
result.pack(pady=15)

tips = tk.Label(
    root,
    text="",
    bg="#101827",
    fg="white",
    wraplength=350
)
tips.pack(pady=10)

root.mainloop()

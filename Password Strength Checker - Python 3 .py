"""Password Strength Checker - Python 3 with Tkinter (no extra installs)."""
import math
import secrets
import string
import tkinter as tk

COMMON = {"password", "123456", "123456789", "12345678", "qwerty", "abc123",
          "password1", "111111", "admin", "welcome", "iloveyou", "letmein",
          "password@123", "admin@123", "india@123"}
SEQUENCES = ("abcdefghijklmnopqrstuvwxyz", "0123456789",
             "qwertyuiop", "asdfghjkl", "zxcvbnm")


def has_sequence(pw):
    low = pw.lower()
    return any(seq[i:i + 3] in low
               for seq in SEQUENCES for i in range(len(seq) - 2))


def check_password(pw):
    """Return (score 0-100, label, entropy bits, suggestions)."""
    if not pw:
        return 0, "Empty", 0.0, ["Type a password."]

    sets = [
        (string.ascii_lowercase, "Add lowercase letters."),
        (string.ascii_uppercase, "Add uppercase letters."),
        (string.digits, "Add numbers."),
        (string.punctuation, "Add symbols."),
    ]
    tips, pool, variety = [], 0, 0
    for chars, tip in sets:
        if any(c in chars for c in pw):
            pool += len(chars)
            variety += 1
        else:
            tips.append(tip)

    # Rough estimate: assumes characters are chosen at random
    entropy = len(pw) * math.log2(pool or 100)
    score = min(len(pw), 16) * 4 + variety * 9

    if len(pw) < 12:
        tips.insert(0, "Use at least 12 characters.")
    if has_sequence(pw):
        score -= 15
        tips.append("Avoid sequences like abc, 123 or qwe.")
    if any(pw[i] == pw[i + 1] == pw[i + 2] for i in range(len(pw) - 2)):
        score -= 15
        tips.append("Avoid repeating one character, like aaa.")
    if len(pw) < 8:
        score = min(score, 35)
    if pw.lower() in COMMON:
        score = 5
        tips.insert(0, "This is a very common password. Change it.")

    score = max(0, min(score, 100))
    label = ("Weak" if score < 40 else "Medium" if score < 70
             else "Strong" if score < 90 else "Very Strong")
    return score, label, entropy, tips


def generate_password(length=16):
    alphabet = string.ascii_letters + string.digits + string.punctuation
    while True:
        pw = "".join(secrets.choice(alphabet) for _ in range(length))
        score, _, _, tips = check_password(pw)
        if not tips and score >= 90:
            return pw


def main():
    root = tk.Tk()
    root.title("Password Strength Checker")
    root.geometry("440x360")

    tk.Label(root, text="Enter password:", font=("Arial", 12)).pack(pady=8)
    var = tk.StringVar()
    entry = tk.Entry(root, textvariable=var, show="*", width=32)
    entry.pack()

    show = tk.BooleanVar()
    tk.Checkbutton(root, text="Show password", variable=show,
                   command=lambda: entry.config(show="" if show.get() else "*")
                   ).pack()

    bar = tk.Canvas(root, width=300, height=16, bg="#ddd", highlightthickness=0)
    bar.pack(pady=8)
    result = tk.Label(root, font=("Arial", 12, "bold"))
    result.pack()
    advice = tk.Label(root, justify="left", wraplength=400)
    advice.pack(pady=8)

    def update(*_):
        score, label, entropy, tips = check_password(var.get())
        colour = ("red" if score < 40 else "orange" if score < 70 else "green")
        bar.delete("all")
        bar.create_rectangle(0, 0, score * 3, 16, fill=colour, width=0)
        result.config(text=f"{label}  ({score}/100, ~{entropy:.0f} bits)")
        advice.config(text="\n".join("• " + t for t in tips) or "Good password!")

    var.trace_add("write", update)
    tk.Button(root, text="Generate strong password",
              command=lambda: var.set(generate_password())).pack()
    update()
    entry.focus()
    root.mainloop()


if __name__ == "__main__":
    main()
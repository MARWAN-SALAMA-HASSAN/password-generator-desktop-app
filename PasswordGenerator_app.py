import tkinter as tk
import random
import string
from tkinter import messagebox
import datetime

def generate_password():
    characters = ""

    if uppercase_var.get():
        characters += string.ascii_uppercase
    if lowercase_var.get():
        characters += string.ascii_lowercase
    if numbers_var.get():
        characters += string.digits
    if special_var.get():
        characters += "!@#$%^&*()_+-=[]{};:/<>?"

    if characters == "":
        messagebox.showwarning("Warning", "Please select at least one option!")
        return

    length = length_var.get()
    password = "".join(random.choice(characters) for _ in range(length))
    
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

    update_strength_ui(password)
    save_password(password)

def update_strength_ui(pw):
    strength = "Weak"
    color = "red"

    if len(pw) >= 12 and any(c.isdigit() for c in pw) and any(c in "!@#$%^&*" for c in pw):
        strength = "Strong"
        color = "#00b894"
    elif len(pw) >= 8:
        strength = "Medium"
        color = "#fdcb6e"

    strength_label.config(text=strength, fg=color)

def save_password(password):
    with open("passwords_log.txt", "a") as f:
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{password} - {now}\n")

def copy_password():
    root.clipboard_clear()
    root.clipboard_append(password_entry.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

root = tk.Tk()
root.title("Password Generator")
root.geometry("450x530")
root.config(bg="#eef6ff")

title_label = tk.Label(root, text="PASSWORD GENERATOR",
                       font=("Arial", 20, "bold"), bg="#eef6ff", fg="#2d3436")
title_label.pack(pady=10)

subtitle_label = tk.Label(root,
       text="Create strong and secure passwords to keep your account safe.",
       font=("Arial", 10), bg="#eef6ff", fg="#555")
subtitle_label.pack()

frame_pw = tk.Frame(root, bg="#eef6ff")
frame_pw.pack(pady=25)

password_entry = tk.Entry(frame_pw, font=("Arial", 18), width=21,
                          bd=0, relief="solid",
                          highlightthickness=2, highlightbackground="#74b9ff")
password_entry.grid(row=0, column=0, padx=6)

refresh_btn = tk.Button(frame_pw, text="⟳", font=("Arial", 18, "bold"),
                        command=generate_password,
                        bg="#dfe6e9", fg="#2d3436", width=2,
                        relief="flat")
refresh_btn.grid(row=0, column=1, padx=5)

copy_btn = tk.Button(frame_pw, text="Copy", font=("Arial", 12, "bold"),
                     command=copy_password, bg="#0984e3", fg="white",
                     width=7, height=1, relief="flat")
copy_btn.grid(row=0, column=2, padx=10)

strength_label = tk.Label(root, text="Weak", font=("Arial", 14, "bold"),
                          fg="red", bg="#eef6ff")
strength_label.pack()

tk.Label(root, text="Password Length:", font=("Arial", 12, "bold"),
         bg="#eef6ff", fg="#2d3436").pack(pady=8)

length_var = tk.IntVar(value=8)
length_slider = tk.Scale(root, from_=4, to=32, orient="horizontal",
                         variable=length_var, length=320,
                         bg="#eef6ff", fg="#2d3436",
                         bd=0, highlightthickness=0,
                         troughcolor="#dfe6e9",
                         sliderrelief="flat")
length_slider.pack()

options_frame = tk.Frame(root, bg="#eef6ff")
options_frame.pack(pady=25)

uppercase_var = tk.BooleanVar(value=True)
lowercase_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
special_var = tk.BooleanVar(value=True)

tk.Checkbutton(options_frame, text="Uppercase (A-Z)", variable=uppercase_var,
               bg="#eef6ff", font=("Arial", 12), fg="#2d3436",
               activebackground="#eef6ff").grid(row=0, column=0, sticky="w", pady=6)

tk.Checkbutton(options_frame, text="Lowercase (a-z)", variable=lowercase_var,
               bg="#eef6ff", font=("Arial", 12), fg="#2d3436").grid(row=1, column=0, sticky="w", pady=6)

tk.Checkbutton(options_frame, text="Numbers (0-9)", variable=numbers_var,
               bg="#eef6ff", font=("Arial", 12), fg="#2d3436").grid(row=2, column=0, sticky="w", pady=6)

tk.Checkbutton(options_frame, text="Special Characters", variable=special_var,
               bg="#eef6ff", font=("Arial", 12), fg="#2d3436").grid(row=3, column=0, sticky="w", pady=6)

generate_btn = tk.Button(root, text="Generate Password",
                         command=generate_password,
                         font=("Arial", 15, "bold"),
                         bg="#00cec9", fg="white",
                         width=20, pady=5, relief="flat")
generate_btn.pack(pady=10)

root.mainloop()
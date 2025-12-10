import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    length = 12
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    password_var.set(password)

def copy_to_clipboard():
    root.clipboard_clear()
    root.clipboard_append(password_var.get())
    messagebox.showinfo("Password Generator", "Password copied to clipboard!")

root = tk.Tk()
root.title("Password Generator")
root.geometry("300x150")

password_var = tk.StringVar()

label = tk.Label(root, text="Generated Password:")
label.pack(pady=10)

password_entry = tk.Entry(root, textvariable=password_var, width=30, state='readonly')
password_entry.pack(pady=5)

generate_button = tk.Button(root, text="Generate Password", command=generate_password)
generate_button.pack(pady=5)

copy_button = tk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard)
copy_button.pack(pady=5)

root.mainloop()
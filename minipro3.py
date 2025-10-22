import tkinter as tk
from tkinter import messagebox
import re

# Function to validate email format
def is_valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
    return re.match(pattern, email)

# Function to handle form submission
def submit_form():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    password = password_entry.get().strip()

    if not name or not email or not password:
        message_label.config(text="All fields are required.", fg="red")
        return

    if not is_valid_email(email):
        message_label.config(text="Invalid email format.", fg="red")
        return

    message_label.config(text="Registration Successful!", fg="green")
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)

# Create the main window
root = tk.Tk()
root.title("Registration Form")
root.geometry("400x250")  # Set window size

# Optional: Set an icon (use your actual .ico file path)
# root.iconbitmap("your_icon.ico")

# Name
name_label = tk.Label(root, text="Name:")
name_label.grid(row=0, column=0, padx=10, pady=10, sticky='e')
name_entry = tk.Entry(root, width=30)
name_entry.grid(row=0, column=1, padx=10, pady=10)

# Email
email_label = tk.Label(root, text="Email:")
email_label.grid(row=1, column=0, padx=10, pady=10, sticky='e')
email_entry = tk.Entry(root, width=30)
email_entry.grid(row=1, column=1, padx=10, pady=10)

# Password
password_label = tk.Label(root, text="Password:")
password_label.grid(row=2, column=0, padx=10, pady=10, sticky='e')
password_entry = tk.Entry(root, width=30, show="*")
password_entry.grid(row=2, column=1, padx=10, pady=10)

# Message label for validation feedback
message_label = tk.Label(root, text="", font=("Arial", 10))
message_label.grid(row=3, column=0, columnspan=2)

# Submit Button using grid
submit_button = tk.Button(root, text="Register", width=20, command=submit_form)
submit_button.grid(row=4, column=0, columnspan=2, pady=20)

# Run the application
root.mainloop()

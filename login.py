import tkinter as tk
from tkinter import messagebox
import csv
import os

# Function to save contact
def save_contact():
    name = name_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()

    if not name or not email or not phone:
        messagebox.showwarning("Input Error", "All fields are required.")
        return

    # Write to CSV
    file_exists = os.path.isfile("contacts.csv")
    with open("contacts.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Name", "Email", "Phone"])
        writer.writerow([name, email, phone])
    
    messagebox.showinfo("Success", "Contact saved successfully!")
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)

# GUI Setup
root = tk.Tk()
root.title("Contact Form")
root.geometry("400x300")

# Form Labels and Entries
tk.Label(root, text="Name").pack(pady=5)
name_entry = tk.Entry(root, width=40)
name_entry.pack()

tk.Label(root, text="Email").pack(pady=5)
email_entry = tk.Entry(root, width=40)
email_entry.pack()

tk.Label(root, text="Phone").pack(pady=5)
phone_entry = tk.Entry(root, width=40)
phone_entry.pack()

# Submit Button
tk.Button(root, text="Submit", command=save_contact, bg="green", fg="white").pack(pady=20)

# Run the app
root.mainloop()
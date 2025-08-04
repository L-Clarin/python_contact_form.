import tkinter as tk
from tkinter import messagebox
import csv
import os

# CSV File name
csv_file = "contact_info.csv"

# If file doesn’t exist, create and write headers
if not os.path.exists(csv_file):
    with open(csv_file, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Email", "contact", "address"])

# Function to handle form submission
def send():
    name = name_entry.get()
    email = email_entry.get()
    contact = contact_entry.get()
    address = address_text.get("1.0", tk.END).strip()
    if not name or not email or not contact or not address:
        messagebox.showwarning("Missing Info", "Please fill in all fields.")
        return

# Write to CSV file
    with open(csv_file, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([name, email, contact, address])

    messagebox.showinfo("Success", "information saved to CSV!")
# Clear the form fields
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    contact_entry.delete(0, tk.END)
    address_text.delete("1.0", tk.END)

# GUI setup
root = tk.Tk()
root.title("Contact Form")
root.geometry("350x380")

tk.Label(root, text="Contact Us", font=("Helvetica", 20, "bold"),  fg="#004d99").pack(pady=20)

tk.Label(root, text="Name", font=("times new roman",12)).pack()
name_entry = tk.Entry(root, width=30, font=("Arial", 12))
name_entry.pack(pady=5)


tk.Label(root, text="Email", font=("times new roman",12)).pack()
email_entry = tk.Entry(root, width=30, font=("Arial", 12))
email_entry.pack(pady=5)

tk.Label(root, text="contact", font=("times new roman",12)).pack()
contact_entry = tk.Entry(root, width=30, font=("Arial", 12))
contact_entry.pack(pady=5)

tk.Label(root, text="address", font=("times new roman",12)).pack()
address_text = tk.Text(root, height=1, width=30, font=("Arial", 12))
address_text.pack(pady=5)

tk.Button(
    root, text="Send", command=send,
    bg="#007acc", fg="white", font=("times new roman", 12, "bold"),
    width=20, relief="flat"
).pack(pady=20)

root.mainloop()
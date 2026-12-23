import tkinter as tk
from tkinter import messagebox
import webbrowser
import os

def handle_login():
    username = entry_user.get()
    password = entry_pass.get()

    # Checking against the values from your HTML code (Kusuma13 / 123)
    if username == "Kusuma13" and password == "123":
        messagebox.showinfo("Login Successful", "Welcome to Net Blood Bank Management!")
        
        # Opens your next HTML page (n3.html) just like your <a> link
        next_page = r"file:///C:/Users/DELL/Desktop/n3.html"
        if os.path.exists(r"C:\Users\DELL\Desktop\n3.html"):
            webbrowser.open(next_page)
        else:
            messagebox.showwarning("File Not Found", "n3.html was not found on Desktop.")
    else:
        messagebox.showerror("Login Failed", "Invalid Username or Password!")

# Main window setup
root = tk.Tk()
root.title("Login Page")
root.geometry("600x550")
root.configure(bg="#f2f2f2")

# Main Header ("Net Blood Bank Management")
header_label = tk.Label(
    root,
    text="Net Blood Bank Management",
    font=("Arial", 22, "bold"),
    bg="#f2f2f2",
    fg="#000000"
)
header_label.pack(pady=(20, 5))

# Horizontal Line (<hr style="width: 60%;">)
hr_top = tk.Frame(root, height=2, width=360, bg="#cccccc")
hr_top.pack(pady=5)

# Subheader ("login page")
sub_label = tk.Label(
    root,
    text="login page",
    font=("Arial", 26, "bold"),
    bg="#f2f2f2",
    fg="#000000"
)
sub_label.pack(pady=(5, 20))

# White Login Box (.login-box)
login_box = tk.Frame(
    root,
    bg="#ffffff",
    padx=30,
    pady=30,
    highlightbackground="#dddddd",
    highlightthickness=1
)
login_box.pack(pady=10)

# Username Label & Input
lbl_user = tk.Label(
    login_box,
    text="Username",
    font=("Arial", 11, "bold"),
    bg="#ffffff",
    anchor="w"
)
lbl_user.pack(fill="x")

entry_user = tk.Entry(login_box, font=("Arial", 12), width=28, bd=1, relief="solid")
entry_user.pack(pady=(5, 15), ipady=5)

# Password Label & Input
lbl_pass = tk.Label(
    login_box,
    text="Password",
    font=("Arial", 11, "bold"),
    bg="#ffffff",
    anchor="w"
)
lbl_pass.pack(fill="x")

entry_pass = tk.Entry(login_box, font=("Arial", 12), width=28, show="*", bd=1, relief="solid")
entry_pass.pack(pady=(5, 15), ipady=5)

# Divider Line (<hr>)
hr_box = tk.Frame(login_box, height=1, bg="#cccccc")
hr_box.pack(fill="x", pady=10)

# Next / Login Button
btn_next = tk.Button(
    login_box,
    text="Next",
    font=("Arial", 12, "bold"),
    bg="#04AA6D",
    fg="#ffffff",
    activebackground="#038c5a",
    activeforeground="#ffffff",
    bd=0,
    cursor="hand2",
    command=handle_login
)
btn_next.pack(fill="x", pady=(10, 0), ipady=8)

# Run the application
root.mainloop()

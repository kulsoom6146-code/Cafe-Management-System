import tkinter as tk
from tkinter import messagebox

class LoginPage(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Crystal Bite Cafe Login")

        # Laptop screen size auto detect
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        # Window size
        win_width = 600
        win_height = 500

        # Center position
        x = (screen_width // 2) - (win_width // 2)
        y = (screen_height // 2) - (win_height // 2)

        self.geometry(f"{win_width}x{win_height}+{x}+{y}")
        self.configure(bg="#f7efe5")
        self.resizable(True, True) # Allow resizing for better flexibility

        # HEADER
        top = tk.Frame(self, bg="#4e342e", height=120)
        top.pack(fill="x")

        tk.Label(
            top,
            text="☕ CRYSTAL BITE CAFE ☕",
            font=("Georgia", 22, "bold italic"),
            bg="#4e342e",
            fg="#fff8e1"
        ).pack(pady=30)

        # LOGIN CARD CENTER
        card = tk.Frame(self, bg="#fffaf3", bd=3, relief="groove")
        card.place(relx=0.5, rely=0.55, anchor="center", width=380, height=300)

        tk.Label(
            card,
            text="🔐 ADMIN LOGIN",
            font=("Georgia", 20, "bold italic"),
            bg="#fffaf3",
            fg="#5d4037"
        ).pack(pady=20)

        tk.Label(
            card,
            text="👤 Username",
            font=("Arial", 12, "bold"),
            bg="#fffaf3"
        ).pack()

        self.username = tk.Entry(card, font=("Arial", 14), width=25)
        self.username.pack(pady=10)

        tk.Label(
            card,
            text="🔑 Password",
            font=("Arial", 12, "bold"),
            bg="#fffaf3"
        ).pack()

        self.password = tk.Entry(card, font=("Arial", 14), width=25, show="*")
        self.password.pack(pady=10)

        tk.Button(
            card,
            text="LOGIN",
            font=("Arial", 14, "bold"),
            bg="#6d4c41",
            fg="white",
            width=18,
            command=self.login
        ).pack(pady=25)

        tk.Label(
            self,
            text="🍽 Welcome To Premium Cafe Management System",
            font=("Arial", 11, "italic"),
            bg="#f7efe5",
            fg="#5d4037"
        ).pack(side="bottom", pady=20)

    def login(self):
        if self.username.get() == "admin" and self.password.get() == "1234":
            self.destroy()
            from cafe_management import Cafe
            Cafe()
        else:
            messagebox.showerror("Error", "Invalid Username or Password")


if __name__ == "__main__":
    app = LoginPage()
    app.mainloop()
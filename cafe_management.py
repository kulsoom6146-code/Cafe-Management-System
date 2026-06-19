import tkinter as tk
from tkinter import messagebox

# ---------------- DATA ----------------
menu_data = {
    "🍳 BREAKFAST": [("Paratha", 120), ("Omelette", 150), ("Pancake", 250)],
    "🍔 MAIN COURSE": [("Burger", 350), ("Sandwich", 300), ("Pizza", 500)],
    "🥤 JUICES": [("Orange Juice", 180), ("Mango Shake", 220), ("Cold Coffee", 250)],
    "🍝 PASTA": [("White Pasta", 450), ("Red Pasta", 420)],
}

deal_data = [
    ("Breakfast Deal", 499),
    ("Burger Deal", 599),
    ("Pizza Deal", 799),
    ("Family Deal", 1499),
    ("Coffee Combo", 299),
]


# ---------------- MAIN APP ----------------
class Cafe:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Cafe POS System")

        # FULL SCREEN OR MAXIMIZED
        self.root.state("zoomed")
        self.root.configure(bg="#f5f1eb")

        self.orders = []

        # HEADER
        tk.Label(
            self.root,
            text="☕ CRYSTAL BITE CAFE DASHBOARD",
            font=("Helvetica", 24, "bold"),
            bg="#2d1b14",
            fg="white",
            pady=12
        ).pack(fill="x")

        # INFO BAR
        info = tk.Frame(self.root, bg="#4e342e", height=30)
        info.pack(fill="x")

        tk.Label(
            info,
            text="📍 Gulshan-e-Iqbal, Karachi",
            bg="#4e342e",
            fg="white"
        ).pack(side="left", padx=20)

        tk.Label(
            info,
            text="🕒 9:00 AM - 12:00 AM",
            bg="#4e342e",
            fg="white"
        ).pack(side="right", padx=20)

        main = tk.Frame(self.root, bg="#f5f1eb")
        main.pack(fill="both", expand=True)

        # ---------------- MENU AREA (Left side) ----------------
        menu_area = tk.Frame(main, bg="#f5f1eb")
        menu_area.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        canvas = tk.Canvas(menu_area, bg="#f5f1eb", highlightthickness=0)
        scroll = tk.Scrollbar(menu_area, orient="vertical", command=canvas.yview)

        canvas.configure(yscrollcommand=scroll.set)

        scroll.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        self.menu_frame = tk.Frame(canvas, bg="#f5f1eb")
        
        # Center the menu frame in the canvas
        def on_canvas_configure(e):
            canvas.itemconfig(self.canvas_window, width=e.width)

        self.canvas_window = canvas.create_window((0, 0), window=self.menu_frame, anchor="nw")
        
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(self.canvas_window, width=e.width))

        self.menu_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.bind_all(
            "<MouseWheel>",
            lambda e: canvas.yview_scroll(int(-1 * (e.delta / 120)), "units")
        )

        # ---------------- BILL PANEL (Right side) ----------------
        bill = tk.Frame(main, bg="white", bd=2, relief="ridge", width=320)
        bill.pack(side="right", fill="y", padx=10, pady=10)
        bill.pack_propagate(False)

        tk.Label(
            bill,
            text="🧾 BILL PANEL",
            font=("Arial", 14, "bold"),
            bg="white"
        ).pack(pady=8)

        self.order_box = tk.Listbox(
            bill,
            bg="#fafafa",
            font=("Arial", 10),
            height=15
        )
        self.order_box.pack(fill="x", padx=10, pady=5)

        cust = tk.LabelFrame(bill, text="👤 Customer Info", bg="#fff8f3")
        cust.pack(fill="x", padx=10, pady=5)

        tk.Label(cust, text="Name:", bg="#fff8f3").grid(row=0, column=0, padx=5, pady=2)
        self.customer = tk.Entry(cust)
        self.customer.grid(row=0, column=1, padx=5, pady=2, sticky="ew")
        cust.grid_columnconfigure(1, weight=1)

        pay = tk.LabelFrame(bill, text="💳 Payment", bg="#eef4ff")
        pay.pack(fill="x", padx=10, pady=5)

        self.payment = tk.StringVar(value="Cash")

        tk.Radiobutton(pay, text="Cash", variable=self.payment, value="Cash", bg="#eef4ff").pack(side="left", expand=True)
        tk.Radiobutton(pay, text="Card", variable=self.payment, value="Card", bg="#eef4ff").pack(side="left", expand=True)
        tk.Radiobutton(pay, text="JazzCash", variable=self.payment, value="JazzCash", bg="#eef4ff").pack(side="left", expand=True)

        self.sub = tk.Label(bill, text="Subtotal: 0", bg="white", font=("Arial", 11))
        self.sub.pack(fill="x", padx=10, pady=2)

        self.tax = tk.Label(bill, text="Tax: 0", bg="#ffebee", fg="red", font=("Arial", 11))
        self.tax.pack(fill="x", padx=10, pady=2)

        self.total = tk.Label(bill, text="Grand Total: 0", bg="#e8f5e9", fg="green", font=("Arial", 12, "bold"))
        self.total.pack(fill="x", padx=10, pady=5)

        btn_container = tk.Frame(bill, bg="white")
        btn_container.pack(pady=10, fill="x")
        btn_container.grid_columnconfigure((0, 1), weight=1)

        tk.Button(btn_container, text="Slip", bg="#6d4c41", fg="white", width=10, command=self.slip).grid(row=0, column=0, padx=4, pady=4, sticky="ew")
        tk.Button(btn_container, text="Delete", bg="#c62828", fg="white", width=10, command=self.delete).grid(row=0, column=1, padx=4, pady=4, sticky="ew")
        tk.Button(btn_container, text="Clear", bg="#455a64", fg="white", width=10, command=self.clear).grid(row=1, column=0, padx=4, pady=4, sticky="ew")
        tk.Button(btn_container, text="Close", bg="#212121", fg="white", width=10, command=self.root.destroy).grid(row=1, column=1, padx=4, pady=4, sticky="ew")

        # ✨ AI ASSISTANT BUTTON
        tk.Button(
            bill,
            text="✨ ASK AI ASSISTANT",
            font=("Arial", 11, "bold"),
            bg="#00695c",
            fg="white",
            command=self.open_ai_assistant
        ).pack(fill="x", padx=10, pady=10)

        self.build_menu()
        self.build_deals()

        self.root.mainloop()

    def open_ai_assistant(self):
        ai_window = tk.Toplevel(self.root)
        ai_window.title("Crystal Bite AI Assistant")
        ai_window.geometry("450x550")
        ai_window.configure(bg="#f5f1eb")
        
        tk.Label(
            ai_window, 
            text="🤖 CRYSTAL BITE AI", 
            font=("Georgia", 16, "bold"),
            bg="#f5f1eb",
            fg="#2d1b14"
        ).pack(pady=10)
        
        chat_frame = tk.Frame(ai_window, bg="white", bd=1, relief="solid")
        chat_frame.pack(fill="both", expand=True, padx=15, pady=5)
        
        chat_display = tk.Text(
            chat_frame, 
            height=15, 
            width=40, 
            state="disabled", 
            wrap="word",
            font=("Arial", 10),
            padx=10,
            pady=10
        )
        chat_display.pack(side="left", fill="both", expand=True)
        
        scroll = tk.Scrollbar(chat_frame, command=chat_display.yview)
        scroll.pack(side="right", fill="y")
        chat_display.config(yscrollcommand=scroll.set)
        
        input_frame = tk.Frame(ai_window, bg="#f5f1eb")
        input_frame.pack(fill="x", padx=15, pady=15)
        
        user_input = tk.Entry(input_frame, font=("Arial", 12), bd=2, relief="groove")
        user_input.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        def send_to_ai():
            query = user_input.get()
            if not query: return
            
            chat_display.config(state="normal")
            chat_display.insert(tk.END, f"👤 You: {query}\n\n", "user")
            chat_display.see(tk.END)
            chat_display.config(state="disabled")
            user_input.delete(0, tk.END)
            
            # Show "Thinking..." message
            chat_display.config(state="normal")
            chat_display.insert(tk.END, "🤖 AI: Thinking...\n", "thinking")
            chat_display.see(tk.END)
            chat_display.config(state="disabled")
            ai_window.update()

            try:
                from ai_engine import CafeAI
                # Passing None to use GROQ_API_KEY environment variable by default
                ai = CafeAI() 
                # Combine menu and deals for AI context
                full_context = {
                    "categories": menu_data,
                    "special_deals": deal_data
                }
                response = ai.ask_assistant(query, full_context)
                
                # Replace "Thinking..." with actual response
                chat_display.config(state="normal")
                # Find the "Thinking..." line and delete it
                idx = chat_display.search("🤖 AI: Thinking...", "1.0", tk.END)
                if idx:
                    line_end = f"{idx.split('.')[0]}.end"
                    chat_display.delete(idx, line_end)
                
                chat_display.insert(tk.END, f"🤖 AI: {response}\n\n" + "-"*35 + "\n\n", "ai")
                chat_display.see(tk.END)
                chat_display.config(state="disabled")
            except Exception as e:
                chat_display.config(state="normal")
                chat_display.insert(tk.END, f"❌ Error: {str(e)}\n\n", "error")
                chat_display.config(state="disabled")

        send_btn = tk.Button(
            input_frame, 
            text="SEND", 
            bg="#4e342e", 
            fg="white", 
            font=("Arial", 10, "bold"),
            command=send_to_ai,
            width=8
        )
        send_btn.pack(side="right")
        
        # Tags for styling
        chat_display.tag_config("user", foreground="#5d4037", font=("Arial", 10, "bold"))
        chat_display.tag_config("ai", foreground="#004d40")
        chat_display.tag_config("thinking", foreground="#757575", font=("Arial", 10, "italic"))
        chat_display.tag_config("error", foreground="#c62828")

        user_input.bind("<Return>", lambda e: send_to_ai())
        user_input.focus_set()

    def build_menu(self):
        for sec, items in menu_data.items():
            box = tk.LabelFrame(
                self.menu_frame,
                text=sec,
                bg="white",
                font=("Arial", 12, "bold")
            )
            box.pack(fill="x", padx=10, pady=10)

            row = tk.Frame(box, bg="white")
            row.pack()

            for name, price in items:
                self.card(row, name, price)

    def build_deals(self):
        box = tk.LabelFrame(
            self.menu_frame,
            text="🔥 DEALS",
            bg="white",
            font=("Arial", 12, "bold")
        )
        box.pack(fill="x", padx=10, pady=10)

        row = tk.Frame(box, bg="white")
        row.pack()

        for name, price in deal_data:
            self.card(row, name, price)

    def card(self, parent, name, price):
        f = tk.Frame(parent, bg="#fffaf3", bd=1, relief="solid", width=160, height=85)
        f.pack(side="left", padx=8, pady=8)
        f.pack_propagate(False)

        tk.Label(f, text=name, bg="#fffaf3").pack(pady=2)
        tk.Label(f, text=f"Rs {price}", bg="#fffaf3").pack()

        tk.Button(
            f,
            text="+ Add",
            bg="#4e342e",
            fg="white",
            command=lambda: self.add(name, price)
        ).pack(pady=4)

    def add(self, name, price):
        self.orders.append((name, price))
        self.update()

    def update(self):
        self.order_box.delete(0, tk.END)

        total = sum(p for _, p in self.orders)
        tax = total * 0.10
        grand = total + tax

        for n, p in self.orders:
            self.order_box.insert(tk.END, f"{n} - Rs {p}")

        self.sub.config(text=f"Subtotal: {total}")
        self.tax.config(text=f"Tax: {tax:.0f}")
        self.total.config(text=f"Grand Total: {grand:.0f}")

    def delete(self):
        sel = self.order_box.curselection()
        if sel:
            self.orders.pop(sel[0])
            self.update()

    def clear(self):
        self.orders.clear()
        self.update()

    def slip(self):
        messagebox.showinfo(
            "Bill Slip",
            f"Customer: {self.customer.get()}\n"
            f"Payment: {self.payment.get()}\n"
            f"Items: {len(self.orders)}\n"
            f"Total: {sum(p for _, p in self.orders)}"
        )


if __name__ == "__main__":
    Login()
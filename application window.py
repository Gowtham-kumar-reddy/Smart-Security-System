import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

# Demo admin credentials
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "Admin@123"

# Database
conn = sqlite3.connect("security_system.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id TEXT PRIMARY KEY
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS access_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    user_id TEXT,
    result TEXT
)
""")

cursor.executemany(
    "INSERT OR IGNORE INTO users (user_id) VALUES (?)",
    [("USER001",), ("USER002",)]
)
conn.commit()

# Colors
BG = "#edf2f7"
NAVY = "#17365d"
BLUE = "#2457a7"
GREEN = "#218838"
RED = "#c62828"
WHITE = "#ffffff"
GREY = "#64748b"

root = tk.Tk()
root.title("Smart Security System")
root.geometry("1000x720")
root.minsize(850, 620)
root.configure(bg=BG)

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Treeview",
    font=("Arial", 10),
    rowheight=28,
    background=WHITE,
    fieldbackground=WHITE
)
style.configure(
    "Treeview.Heading",
    font=("Arial", 10, "bold"),
    background="#dbeafe",
    foreground=NAVY
)

# Main screen container
screen = tk.Frame(root, bg=BG)
screen.pack(fill="both", expand=True)


def clear_screen():
    for widget in screen.winfo_children():
        widget.destroy()


# ---------------- ADMIN LOGIN ----------------

def show_login():
    clear_screen()

    login_card = tk.Frame(
        screen, bg=WHITE, padx=40, pady=35,
        highlightbackground="#cbd5e1",
        highlightthickness=1
    )
    login_card.place(
        relx=0.5, rely=0.5,
        anchor="center", width=420
    )

    tk.Label(
        login_card,
        text="SMART SECURITY",
        font=("Arial", 22, "bold"),
        bg=WHITE, fg=NAVY
    ).pack(pady=(0, 5))

    tk.Label(
        login_card,
        text="ADMIN LOGIN",
        font=("Arial", 13, "bold"),
        bg=WHITE, fg=GREY
    ).pack(pady=(0, 25))

    tk.Label(
        login_card, text="Username",
        font=("Arial", 11, "bold"),
        bg=WHITE, fg=NAVY
    ).pack(anchor="w")

    username_entry = tk.Entry(
        login_card, font=("Arial", 12),
        relief="solid", bd=1
    )
    username_entry.pack(fill="x", pady=(5, 15), ipady=7)

    tk.Label(
        login_card, text="Password",
        font=("Arial", 11, "bold"),
        bg=WHITE, fg=NAVY
    ).pack(anchor="w")

    password_entry = tk.Entry(
        login_card, font=("Arial", 12),
        show="*", relief="solid", bd=1
    )
    password_entry.pack(fill="x", pady=(5, 20), ipady=7)

    login_message = tk.Label(
        login_card, text="",
        font=("Arial", 10),
        bg=WHITE, fg=RED
    )
    login_message.pack()

    def check_login():
        username = username_entry.get().strip()
        password = password_entry.get()

        if (username == ADMIN_USERNAME and
                password == ADMIN_PASSWORD):
            show_dashboard()
        else:
            login_message.config(
                text="Invalid username or password."
            )
            password_entry.delete(0, tk.END)

    tk.Button(
        login_card,
        text="LOGIN",
        command=check_login,
        bg=BLUE, fg=WHITE,
        font=("Arial", 12, "bold"),
        relief="flat", pady=10
    ).pack(fill="x", pady=(10, 12))

    tk.Label(
        login_card,
        text="Educational software simulation",
        font=("Arial", 9),
        bg=WHITE, fg=GREY
    ).pack(pady=(5, 0))

    password_entry.bind("<Return>", lambda event: check_login())
    username_entry.focus_set()


# ---------------- DASHBOARD ----------------

def show_dashboard():
    clear_screen()

    header = tk.Frame(screen, bg=NAVY, padx=22, pady=18)
    header.pack(fill="x")

    heading_row = tk.Frame(header, bg=NAVY)
    heading_row.pack(fill="x")

    tk.Label(
        heading_row,
        text="BIOMETRIC SECURITY SYSTEM",
        font=("Arial", 21, "bold"),
        bg=NAVY, fg=WHITE
    ).pack(side="left")

    tk.Button(
        heading_row,
        text="Logout",
        command=show_login,
        bg="#475569", fg=WHITE,
        font=("Arial", 10, "bold"),
        relief="flat", padx=15, pady=6
    ).pack(side="right")

    tk.Label(
        header,
        text="Admin Dashboard | Python Software Simulation",
        font=("Arial", 11),
        bg=NAVY, fg="#bfdbfe"
    ).pack(anchor="w", pady=(5, 0))

    main = tk.Frame(screen, bg=BG, padx=18, pady=16)
    main.pack(fill="both", expand=True)

    left = tk.Frame(main, bg=BG)
    left.pack(side="left", fill="both", expand=True, padx=(0, 12))

    right = tk.Frame(main, bg=BG, width=270)
    right.pack(side="right", fill="y")
    right.pack_propagate(False)

    # Authentication card
    auth = tk.Frame(
        left, bg=WHITE, padx=18, pady=16,
        highlightbackground="#cbd5e1",
        highlightthickness=1
    )
    auth.pack(fill="x", pady=(0, 12))

    tk.Label(
        auth, text="USER AUTHENTICATION",
        font=("Arial", 14, "bold"),
        bg=WHITE, fg=NAVY
    ).pack(anchor="w", pady=(0, 12))

    tk.Label(
        auth, text="Enter User ID",
        font=("Arial", 11, "bold"),
        bg=WHITE, fg="#334155"
    ).pack(anchor="w")

    user_entry = tk.Entry(
        auth, font=("Arial", 13),
        relief="solid", bd=1
    )
    user_entry.pack(fill="x", pady=(6, 12), ipady=6)

    buttons = tk.Frame(auth, bg=WHITE)
    buttons.pack(fill="x")

    # Verification status
    result_card = tk.Frame(
        left, bg=WHITE, padx=18, pady=12,
        highlightbackground="#cbd5e1",
        highlightthickness=1
    )
    result_card.pack(fill="x", pady=(0, 12))

    tk.Label(
        result_card, text="VERIFICATION STATUS",
        font=("Arial", 11, "bold"),
        bg=WHITE, fg=NAVY
    ).pack(anchor="w")

    status_label = tk.Label(
        result_card, text="READY TO VERIFY",
        font=("Arial", 17, "bold"),
        bg=WHITE, fg=GREY
    )
    status_label.pack(anchor="w", pady=(7, 2))

    detail_label = tk.Label(
        result_card,
        text="Enter a registered demo User ID.",
        font=("Arial", 10),
        bg=WHITE, fg="#475569"
    )
    detail_label.pack(anchor="w")

    # History table
    history_card = tk.Frame(
        left, bg=WHITE, padx=10, pady=10,
        highlightbackground="#cbd5e1",
        highlightthickness=1
    )
    history_card.pack(fill="both", expand=True)

    tk.Label(
        history_card, text="ACCESS HISTORY",
        font=("Arial", 13, "bold"),
        bg=WHITE, fg=NAVY
    ).pack(anchor="w", pady=(0, 8))

    history_table = ttk.Treeview(
        history_card,
        columns=("time", "user", "result"),
        show="headings"
    )
    history_table.heading("time", text="Timestamp")
    history_table.heading("user", text="User ID")
    history_table.heading("result", text="Result")
    history_table.column("time", width=150)
    history_table.column("user", width=95)
    history_table.column("result", width=85)
    history_table.pack(fill="both", expand=True)

    # Statistics
    stats = tk.Frame(
        right, bg=WHITE, padx=14, pady=14,
        highlightbackground="#cbd5e1",
        highlightthickness=1
    )
    stats.pack(fill="x", pady=(0, 12))

    tk.Label(
        stats, text="SYSTEM STATISTICS",
        font=("Arial", 12, "bold"),
        bg=WHITE, fg=NAVY
    ).pack(anchor="w", pady=(0, 10))

    def stat_row(title, color):
        tk.Label(
            stats, text=title,
            font=("Arial", 10),
            bg=WHITE, fg="#475569"
        ).pack(anchor="w", pady=(5, 0))

        number = tk.Label(
            stats, text="0",
            font=("Arial", 20, "bold"),
            bg=WHITE, fg=color
        )
        number.pack(anchor="w")
        return number

    users_count = stat_row("Registered Users", BLUE)
    granted_count = stat_row("Successful Verifications", GREEN)
    denied_count = stat_row("Denied Attempts", RED)

    # Registered users
    user_card = tk.Frame(
        right, bg=WHITE, padx=12, pady=12,
        highlightbackground="#cbd5e1",
        highlightthickness=1
    )
    user_card.pack(fill="both", expand=True)

    tk.Label(
        user_card, text="REGISTERED USERS",
        font=("Arial", 12, "bold"),
        bg=WHITE, fg=NAVY
    ).pack(anchor="w", pady=(0, 8))

    users_list = tk.Listbox(
        user_card, font=("Arial", 10),
        relief="flat", bg="#f8fafc",
        selectbackground=BLUE
    )
    users_list.pack(fill="both", expand=True)

    # Dashboard functions
    def refresh_data():
        cursor.execute("SELECT user_id FROM users ORDER BY user_id")
        users = cursor.fetchall()

        users_list.delete(0, tk.END)
        for user in users:
            users_list.insert(tk.END, user[0])

        for item in history_table.get_children():
            history_table.delete(item)

        cursor.execute("""
            SELECT timestamp, user_id, result
            FROM access_history ORDER BY id DESC
        """)

        for record in cursor.fetchall():
            history_table.insert("", tk.END, values=record)

        cursor.execute("SELECT COUNT(*) FROM users")
        users_count.config(text=str(cursor.fetchone()[0]))

        cursor.execute(
            "SELECT COUNT(*) FROM access_history WHERE result='Granted'"
        )
        granted_count.config(text=str(cursor.fetchone()[0]))

        cursor.execute(
            "SELECT COUNT(*) FROM access_history WHERE result='Denied'"
        )
        denied_count.config(text=str(cursor.fetchone()[0]))

    def register_user():
        user_id = user_entry.get().strip().upper()

        if not user_id:
            messagebox.showwarning(
                "Input Required", "Enter a User ID.",
                parent=root
            )
            return

        try:
            cursor.execute(
                "INSERT INTO users (user_id) VALUES (?)",
                (user_id,)
            )
            conn.commit()
            status_label.config(text="USER REGISTERED", fg=GREEN)
            detail_label.config(
                text=f"{user_id} registered successfully."
            )
            refresh_data()
            messagebox.showinfo(
                "Registration", "User registered successfully.",
                parent=root
            )
        except sqlite3.IntegrityError:
            messagebox.showwarning(
                "Already Registered",
                "This User ID already exists.",
                parent=root
            )

    def verify_user():
        user_id = user_entry.get().strip().upper()

        if not user_id:
            messagebox.showwarning(
                "Input Required", "Enter a User ID.",
                parent=root
            )
            return

        cursor.execute(
            "SELECT user_id FROM users WHERE user_id = ?",
            (user_id,)
        )
        found = cursor.fetchone() is not None

        result = "Granted" if found else "Denied"
        timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        cursor.execute("""
            INSERT INTO access_history (timestamp, user_id, result)
            VALUES (?, ?, ?)
        """, (timestamp, user_id, result))
        conn.commit()

        if found:
            status_label.config(text="ACCESS GRANTED", fg=GREEN)
            detail_label.config(text="Authorized demo user verified.")
        else:
            status_label.config(text="ACCESS DENIED", fg=RED)
            detail_label.config(text="User ID is not registered.")

        refresh_data()

    def clear_fields():
        user_entry.delete(0, tk.END)
        status_label.config(text="READY TO VERIFY", fg=GREY)
        detail_label.config(text="Enter a registered demo User ID.")

    tk.Button(
        buttons, text="Register User",
        command=register_user,
        bg=GREEN, fg=WHITE,
        font=("Arial", 10, "bold"),
        relief="flat", padx=10, pady=7
    ).pack(side="left", padx=(0, 6))

    tk.Button(
        buttons, text="Verify User",
        command=verify_user,
        bg=BLUE, fg=WHITE,
        font=("Arial", 10, "bold"),
        relief="flat", padx=10, pady=7
    ).pack(side="left", padx=6)

    tk.Button(
        buttons, text="Clear",
        command=clear_fields,
        bg="#64748b", fg=WHITE,
        font=("Arial", 10, "bold"),
        relief="flat", padx=12, pady=7
    ).pack(side="left", padx=6)

    tk.Label(
        screen,
        text="Educational software prototype | No real fingerprint sensor connected",
        font=("Arial", 9), bg=BG, fg=GREY, pady=7
    ).pack(fill="x")

    refresh_data()


def close_app():
    conn.close()
    root.destroy()


root.protocol("WM_DELETE_WINDOW", close_app)

# Show login screen first
show_login()

root.mainloop()


import os
import math
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from loader import load_processes

BG = "#1e1e1e"

TEAM = [("ESHAL HUSSAIN", "2024-CS-813"),
        ("ATIFA HABIB", "2024-CS-815"),
        ("ZAINAB NADEEM", "2024-CS-838")]

def draw_spiral(canvas, cx, cy, size, n=20, step=7):
    # ghoomte hue chhote hote squares = screenshot wala spiral
    for i in range(n):
        s = size * (0.92 ** i)
        a = math.radians(step * i) + math.pi / 4
        pts = []
        for k in range(4):
            th = a + k * math.pi / 2
            pts += [cx + s * math.cos(th), cy + s * math.sin(th)]
        canvas.create_polygon(pts, outline="#4d4842", fill="", width=1)

def team_info(root):
    win = tk.Toplevel(root)
    win.title("Team Info")
    win.configure(bg=BG)
    win.resizable(False, False)
    tk.Label(win, text="Team Members", font=("Georgia", 16, "bold"),
             fg="white", bg=BG).grid(row=0, column=0, columnspan=2, padx=30, pady=(20, 12))
    for i, (name, roll) in enumerate(TEAM, start=1):
        tk.Label(win, text=name, font=("Segoe UI", 12, "bold"), fg="white",
                 bg=BG, anchor="w").grid(row=i, column=0, padx=(30, 20), pady=6, sticky="w")
        tk.Label(win, text=roll, font=("Segoe UI", 12), fg="#e08a1e",
                 bg=BG).grid(row=i, column=1, padx=(0, 30), pady=6)
    tk.Button(win, text="Close", width=10, command=win.destroy).grid(
        row=len(TEAM) + 1, column=0, columnspan=2, pady=20)
    win.transient(root)
    win.grab_set()

def show_welcome(root, on_start):
    for w in root.winfo_children():
        w.destroy()
    root.configure(bg=BG)

    bg = tk.Canvas(root, bg=BG, highlightthickness=0)
    bg.place(x=0, y=0, relwidth=1, relheight=1)
    draw_spiral(bg, 0, 260, 300)

    path, algo, n = tk.StringVar(), tk.StringVar(value="FCFS"), tk.StringVar(value="0")

    tk.Label(root, text="CPU Scheduling", font=("Georgia", 36, "bold"), fg="white", bg=BG).pack(pady=(40, 0))
    tk.Label(root, text="Simulation", font=("Georgia", 14, "bold italic"), fg="white", bg=BG).pack()

    form = tk.Frame(root, bg=BG)
    form.pack(pady=50)
    lbl = dict(font=("Segoe UI", 14, "bold"), fg="white", bg=BG)

    tk.Label(form, text="Algorithm:", **lbl).grid(row=0, column=0, padx=20, pady=12, sticky="w")
    ttk.Combobox(form, textvariable=algo, state="readonly", width=18,
                 values=["FCFS", "SJF", "Priority Scheduling", "Round Robin"]).grid(row=0, column=1)

    tk.Label(form, text="Source:", **lbl).grid(row=1, column=0, padx=20, pady=12, sticky="w")
    browse_btn = tk.Button(form, text="Browse", width=20)
    browse_btn.grid(row=1, column=1)

    tk.Label(form, text="# of Process:", **lbl).grid(row=2, column=0, padx=20, pady=12, sticky="w")
    tk.Entry(form, textvariable=n, width=21).grid(row=2, column=1)
    tk.Label(form, text="(0 <= N <= 10)", fg="white", bg=BG).grid(row=2, column=2, padx=10)

    def browse():
        p = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        if p:
            path.set(p)
            browse_btn.config(text=os.path.basename(p))
    browse_btn.config(command=browse)

    def start():
        try:
            count = int(n.get())
        except ValueError:
            return messagebox.showerror("Error", "# of Process mein number likho")
        if not path.get():
            return messagebox.showerror("Error", "Pehle Source file Browse karo")
        try:
            procs = load_processes(path.get(), count)
        except Exception as e:
            return messagebox.showerror("Error", str(e))
        on_start(algo.get(), procs)

    tk.Button(root, text="Start", font=("Segoe UI", 12, "bold"), width=14, command=start).pack()

    tk.Button(root, text="Team Info", font=("Segoe UI", 9, "italic bold"),
              command=lambda: team_info(root)
              ).place(x=10, rely=1.0, y=-10, anchor="sw")
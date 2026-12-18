import tkinter as tk
from tkinter import ttk
from scheduler import pick_next, QUANTUM

BG = "#1e1e1e"
TICK = 10    # simulated ms per step
DELAY = 20   # real ms do ticks ke beech (chhota = tez simulation)

class SimulationScreen:
    def __init__(self, root, algo, procs, on_back):
        for w in root.winfo_children():
            w.destroy()
        root.configure(bg=BG)
        self.root, self.algo, self.procs, self.on_back = root, algo, procs, on_back

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Orange.Horizontal.TProgressbar", background="#e08a1e", troughcolor="#e6e6e6")

        big = dict(font=("Segoe UI", 13, "bold"), fg="white", bg=BG)
        self.cpu = tk.StringVar()
        self.avg_wait, self.avg_tat, self.total = tk.StringVar(), tk.StringVar(), tk.StringVar()
        self.ready, self.order_txt = tk.StringVar(), tk.StringVar()

        # ---- left side ----
        left = tk.Frame(root, bg=BG)
        left.place(x=10, y=10, width=420, height=650)
        fields = [("Algorithm:", tk.StringVar(value=algo), 25, 0),
                  ("CPU:", self.cpu, 10, 1),
                  ("Average Waiting Time:", self.avg_wait, 10, 3),
                  ("Average Turnaround Time:", self.avg_tat, 10, 4),
                  ("Total Execution Time:", self.total, 10, 5)]
        for text, var, width, row in fields:
            tk.Label(left, text=text, **big).grid(row=row, column=0, sticky="w", pady=14)
            tk.Entry(left, textvariable=var, width=width, state="readonly",
                     font=("Segoe UI", 12, "bold")).grid(row=row, column=1, padx=10)

        tk.Label(left, text="Ready Queue", font=("Segoe UI", 11, "bold italic"),
                 fg="white", bg=BG).grid(row=6, column=0, columnspan=2, pady=(60, 4))
        tk.Label(left, textvariable=self.ready, font=("Segoe UI", 12, "bold italic"),
                 bg="#d9d9d9", anchor="w", width=45, relief="sunken").grid(row=7, column=0, columnspan=2)

        tk.Label(left, text="Execution Order", font=("Segoe UI", 11, "bold italic"),
                 fg="white", bg=BG).grid(row=8, column=0, columnspan=2, pady=(25, 4))
        tk.Label(left, textvariable=self.order_txt, font=("Segoe UI", 10, "bold"),
                 fg="#e08a1e", bg=BG, wraplength=400, justify="left").grid(row=9, column=0, columnspan=2)

        btns = tk.Frame(left, bg=BG)
        btns.grid(row=10, column=0, columnspan=2, pady=20, sticky="w")
        tk.Button(btns, text="Back", width=10, command=self.back).pack(side="left", padx=(0, 10))
        self.res_btn = tk.Button(btns, text="Results", width=10, state="disabled", command=self.show_results)
        self.res_btn.pack(side="left")

        # ---- right side (10 rows) ----
        right = tk.Frame(root, bg=BG)
        right.place(x=450, y=10)
        head = dict(font=("Segoe UI", 13, "bold"), fg="white", bg=BG)
        for col, text in [(0, "Priority"), (2, "Status Bar"), (3, "Remaining Burst Time"), (4, "Waiting Time")]:
            tk.Label(right, text=text, **head).grid(row=0, column=col, padx=15, pady=8)

        self.bars, self.rem, self.wait = [], [], []
        small = dict(font=("Segoe UI", 10, "bold"), fg="white", bg=BG)
        for i in range(10):
            p = procs[i] if i < len(procs) else None
            tk.Label(right, text=p.priority if p else 0, **small).grid(row=i + 1, column=0, pady=13)
            tk.Label(right, text=f"P{i + 1}:", **small).grid(row=i + 1, column=1)
            bar = ttk.Progressbar(right, length=280, maximum=p.burst if p else 100,
                                  style="Orange.Horizontal.TProgressbar")
            bar.grid(row=i + 1, column=2, padx=10)
            r = tk.Label(right, text=f"{p.remaining}ms" if p else "0", **small)
            w = tk.Label(right, text="0", **small)
            r.grid(row=i + 1, column=3)
            w.grid(row=i + 1, column=4)
            self.bars.append(bar)
            self.rem.append(r)
            self.wait.append(w)

        # ---- engine ----
        self.ready_list = list(procs)
        self.cur, self.used, self.t = None, 0, 0
        self.order = []
        self.ready.set(" ".join(p.name for p in self.ready_list))
        self.job = root.after(DELAY, self.tick)

    def refresh(self):
        self.cpu.set(self.cur.name if self.cur else "")
        self.ready.set(" ".join(p.name for p in self.ready_list))
        self.order_txt.set(" > ".join(self.order))
        for i, p in enumerate(self.procs):
            self.bars[i]["value"] = p.burst - p.remaining
            self.rem[i].config(text=f"{p.remaining}ms")
            self.wait[i].config(text=f"{p.waiting}ms")

    def tick(self):
        if self.cur is None:                      # CPU khali hai to agla process lo
            self.cur = pick_next(self.algo, self.ready_list)
            self.ready_list.remove(self.cur)
            self.used = 0
            self.order.append(self.cur.name)
        c = self.cur
        dt = min(TICK, c.remaining)
        c.remaining -= dt                         # running process aage barha
        self.used += dt
        self.t += dt
        for p in self.ready_list:                 # line wale intezar karte rahe
            p.waiting += dt
        self.refresh()

        if c.remaining == 0:                      # process khatam
            c.completion = self.t
            self.cur = None
        elif self.algo == "Round Robin" and self.used >= QUANTUM:
            self.ready_list.append(c)             # quantum khatam, line ke end pe
            self.cur = None

        if self.cur or self.ready_list:
            self.job = self.root.after(DELAY, self.tick)
        else:
            self.finish()

    def finish(self):
        self.refresh()
        self.cpu.set("")
        self.ready.set("")
        n = len(self.procs)
        self.avg_wait.set(f"{sum(p.waiting for p in self.procs) / n:.1f}ms")
        self.avg_tat.set(f"{sum(p.completion for p in self.procs) / n:.1f}ms")
        self.total.set(f"{max(p.completion for p in self.procs)}ms")
        self.res_btn.config(state="normal")

    def show_results(self):
        win = tk.Toplevel(self.root)
        win.title("Results")
        win.configure(bg=BG)
        cols = ("Process", "Burst", "Priority", "Waiting", "Turnaround")
        tree = ttk.Treeview(win, columns=cols, show="headings", height=len(self.procs))
        for c in cols:
            tree.heading(c, text=c)
            tree.column(c, width=100, anchor="center")
        for p in self.procs:
            tat = p.completion                    # arrival 0 hai
            tree.insert("", "end", values=(p.name, f"{p.burst}ms", p.priority,
                                           f"{tat - p.burst}ms", f"{tat}ms"))
        tree.pack(padx=15, pady=15)

    def back(self):
        if self.job:
            self.root.after_cancel(self.job)      # chalta timer band karo
        self.on_back()
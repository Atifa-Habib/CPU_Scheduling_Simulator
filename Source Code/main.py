import tkinter as tk
from welcome import show_welcome
from simulation import SimulationScreen

root = tk.Tk()
root.title("CPU Scheduling Simulator")
root.geometry("990x590")

def go_welcome():
    root.geometry("990x590")
    show_welcome(root, on_start)

def on_start(algo, procs):
    root.geometry("1300x680")
    SimulationScreen(root, algo, procs, go_welcome)

show_welcome(root, on_start)
root.mainloop()
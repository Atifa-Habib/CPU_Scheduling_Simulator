import os
from loader import load_processes
from scheduler import pick_next, QUANTUM

def run(algo, procs, tick=10):
    ready, t, cur, used, order = list(procs), 0, None, 0, []
    while ready or cur:
        if cur is None:
            cur = pick_next(algo, ready)
            ready.remove(cur)
            used = 0
            order.append(cur.name)
        cur.remaining -= tick
        used += tick
        t += tick
        for p in ready:
            p.waiting += tick
        if cur.remaining == 0:
            cur.completion = t
            cur = None
        elif algo == "Round Robin" and used >= QUANTUM:
            ready.append(cur)
            cur = None
    return order, t

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "processes.txt")
for algo in ["FCFS", "SJF", "Priority Scheduling", "Round Robin"]:
    procs = load_processes(path, 5)
    order, total = run(algo, procs)
    n = len(procs)
    print(algo, "|", " ".join(order))
    print("   avg waiting:", sum(p.waiting for p in procs) / n,
          "| avg turnaround:", sum(p.completion for p in procs) / n,
          "| total:", total)
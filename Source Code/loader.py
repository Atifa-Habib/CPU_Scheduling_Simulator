from process import Process

def load_processes(path, n):
    with open(path) as f:
        rows = [line.split() for line in f if line.strip()]
    if n < 1 or n > 10:
        raise ValueError("Process ki tadaad 1 se 10 ke beech honi chahiye")
    if len(rows) < n:
        raise ValueError(f"File mein sirf {len(rows)} process hain, {n} chahiye")
    procs = []
    for i, parts in enumerate(rows[:n], start=1):
        burst = int(parts[0])
        priority = int(parts[1]) if len(parts) > 1 else 0
        procs.append(Process(i, burst, priority))
    return procs
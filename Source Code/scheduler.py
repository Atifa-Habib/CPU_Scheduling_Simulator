QUANTUM = 100   # Round Robin ka time slice (ms)

def pick_next(algo, ready):
    """Ready queue (list) mein se agla process chunta hai."""
    if algo == "SJF":
        return min(ready, key=lambda p: p.remaining)    # sabse chota burst
    if algo == "Priority Scheduling":
        return max(ready, key=lambda p: p.priority)     # sabse bara number = high priority
    return ready[0]                                     # FCFS aur Round Robin: line ka pehla banda
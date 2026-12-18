from dataclasses import dataclass, field

@dataclass
class Process:
    id: int                      # P1 ka 1, P2 ka 2...
    burst: int                   # total kitna time chahiye (ms)
    priority: int                # bara number = zyada priority
    remaining: int = field(init=False)   # abhi kitna bacha hai
    waiting: int = 0             # ready queue mein kitna intezar kiya
    completion: int = 0          # kis waqt khatam hua

    def __post_init__(self):
        self.remaining = self.burst   # shuru mein poora time baqi hai

    @property
    def name(self):
        return f"P{self.id}"
        
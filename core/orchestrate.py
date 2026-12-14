from collections import defaultdict, deque
from .models import Plan


def build_batches(plan: Plan):
    tasks = {t.id: t for t in plan.tasks}
    indeg = {tid: 0 for tid in tasks}
    children = defaultdict(list)
    for t in plan.tasks:
        for dep in t.depends_on:
            if dep in tasks:
                children[dep].append(t.id)
                indeg[t.id] += 1
    q = deque([tid for tid, d in indeg.items() if d == 0])
    batches = []
    while q:
        batch = list(q)
        batches.append(batch)
        q.clear()
        for tid in batch:
            for ch in children[tid]:
                indeg[ch] -= 1
                if indeg[ch] == 0:
                    q.append(ch)
    plan.batches = batches
    return plan

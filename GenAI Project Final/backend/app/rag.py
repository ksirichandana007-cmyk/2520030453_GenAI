import math, re
from collections import Counter
from .config import ROOT
def toks(s): return [t for t in re.split(r"[\s.,?!:;()।]+", s.lower()) if len(t) > 2]
STOP = set("the and for how what can are with this that from your you should does get".split())
def search(query, k=2):
    docs = [(p.stem, p.read_text(encoding="utf-8")) for p in sorted((ROOT / "knowledge").glob("*.md"))]
    if not docs: return []
    bags = [Counter(toks(t)) for _, t in docs]
    avg = sum(sum(b.values()) for b in bags) / len(bags)
    scored = []
    for (name, text), bag in zip(docs, bags):
        score, hits = 0.0, 0
        for t in set(toks(query)) - STOP:
            if t in bag:
                hits += 1
                df = sum(t in b for b in bags)
                score += math.log(1 + (len(docs)-df+.5)/(df+.5)) * bag[t]*2.2/(bag[t]+1.2*(.25+.75*sum(bag.values())/avg))
        if hits >= 2: scored.append((score, name, text))
    return [{"source": n, "text": t} for _, n, t in sorted(scored, reverse=True)[:k]]

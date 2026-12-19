"""Parse the Somali dictionary into headwords: {headword: [(field tag, definition)]}."""
import re
from collections import defaultdict
from pathlib import Path
T = (Path(__file__).resolve().parent.parent / "data/dictionary/plain.txt").read_text()
HEAD = re.compile(r"(?<![\w.’'\-])([^\W\d_][\w’'\-]*)[¹²³⁴⁵⁶]? (m\.[a-z/.0-9]+|f\.[a-z0-9]+|s)(?: \((?![a-z]{2,7}\.\))[^)]{0,60}\))?(?: \(([a-z]{2,7})\.\))? ")
def entries():
    ms = list(HEAD.finditer(T)); out = defaultdict(list)
    for a, b in zip(ms, ms[1:] + [None]):
        out[re.sub("[¹²³⁴⁵⁶⁷⁸⁹]", "", a.group(1)).lower()].append((a.group(3) or "", T[a.end(): b.start() if b else a.end() + 300].strip()[:400]))
    return out
if __name__ == "__main__":
    E = entries(); by = defaultdict(list)
    for h, v in E.items():
        for tag, d in v:
            if tag in ("kiim", "fiis", "baay", "xis", "jool", "juqr", "daaw", "bot"): by[tag].append(h)
    print(len(E), {k: len(v) for k, v in by.items()})
    for k, v in by.items(): print("\n" + k, " ".join(sorted(set(v))))

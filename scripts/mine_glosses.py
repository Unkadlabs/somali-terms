"""Find what Somali writers put beside an English term: "xxx (artificial intelligence)"
and "artificial intelligence (xxx)". This gives candidate terms that no model supplied."""

import json
import re
from collections import defaultdict
from multiprocessing import Pool

from concepts import CONCEPTS, DATA
from corpora import ROOT, chunks, read

EXTRA = {
    "a01": ["artificial intelligence", "AI", "A.I"], "a02": ["machine learning"], "a05": ["algorithm", "algorithms"],
    "a06": ["dataset", "datasets", "data set"], "a08": ["language model", "language models", "LLM"],
    "a09": ["chatbot", "chatbots"], "a11": ["natural language processing", "NLP"], "a15": ["robot", "robots"],
    "a14": ["facial recognition", "face recognition"], "a17": ["generative AI", "generative artificial intelligence"],
    "a18": ["algorithmic bias", "AI bias"], "a19": ["hallucination", "hallucinations"],
    "a22": ["deepfake", "deepfakes", "deep fake"], "a04": ["neural network", "neural networks"],
    "a13": ["speech recognition", "voice recognition"], "a21": ["alignment", "AI alignment"],
    "c07": ["cybersecurity", "cyber security"], "c08": ["hacker", "hackers"], "c01": ["computer", "computers"],
    "c04": ["website", "websites"], "c09": ["mobile app", "app", "apps", "application"],
    "c11": ["programming", "computer programming", "coding"], "c12": ["cloud computing", "cloud"],
    "h01": ["vaccine", "vaccines"], "h05": ["high blood pressure", "hypertension"], "h06": ["antibiotic", "antibiotics"],
    "h09": ["solar energy", "solar"],
}
ALIASES = {c[0]: EXTRA.get(c[0], [c[2]]) for c in CONCEPTS}
W = r"[^\W\d_][\w'’\-]*"
PAT = {}
for cid, names in ALIASES.items():
    alt = "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))
    flags = 0 if cid in ("a01", "a08", "a11", "h08") else re.I
    if cid in ("a01", "a08", "a11", "h08"):
        alt = "|".join(a if a.isupper() else f"(?i:{a})" for a in alt.split("|"))
    q = "[\"“”'‘’]?"
    PAT[cid] = (
        re.compile(rf"((?:{W}\s+){{1,5}})[\(\[]\s*{q}(?:{alt}){q}\s*(?:[,/\-–]\s*[\w.]+\s*)?[\)\]]", flags),
        re.compile(rf"\b(?:{alt})\b{q}\s*[\(\[]\s*([^\)\]\n]{{3,60}})[\)\]]", flags),
    )


def work(unit):
    hits = []
    for text, s in read(unit):
        if "(" not in text and "[" not in text:
            continue
        low = text.lower()
        for cid, names in ALIASES.items():
            if any(n.lower() in low for n in names):
                for side, p in zip(("before", "inside"), PAT[cid]):
                    for m in p.finditer(text):
                        hits.append((cid, side, " ".join(m.group(1).split()).lower(), s))
    return unit[0], hits


if __name__ == "__main__":
    # (concept, side, phrase) -> [count, websites]
    agg = defaultdict(lambda: [0, set()])
    units = [u for u in chunks() if u[0] in ("fineweb2", "somaliweb_v1")]
    with Pool(10) as pool:
        for corpus, hits in pool.imap_unordered(work, units):
            for cid, side, phrase, s in hits:
                a = agg[(cid, side, phrase)]
                a[0] += 1
                if s:
                    a[1].add(s)
    out = defaultdict(list)
    for (cid, side, phrase), (n, sites) in agg.items():
        out[cid].append({"side": side, "phrase": phrase, "n": n, "sites": len(sites)})
    for v in out.values():
        v.sort(key=lambda r: (-r["sites"], -r["n"]))
    (DATA / "glosses.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print({c[2]: sum(r["n"] for r in out.get(c[0], [])) for c in CONCEPTS})

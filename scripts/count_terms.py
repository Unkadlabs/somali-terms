"""Count every candidate term in every corpus, with real text samples for checking meaning."""

import json
import random
import re
from collections import Counter, defaultdict
from multiprocessing import Pool

from concepts import CONCEPTS, DATA, SET
from corpora import ROOT, chunks, read

# Candidates that no model had to supply: from mined glosses, spelling variants seen in the
# web text, and Qor. The English term itself is always added.
EXTRA = {
    "a01": ["garaad gacmeed", "garaad macmal", "caqli macmal", "caqliga samayska ah", "caqli gacmeed", "maskax gacmeed",
            "sirdoonka artificial", "sirdoonka farsamada", "maskaxda macmalka ah", "AI"],
    "a02": ["barashada mishiinka", "barashada makiinadda"],
    "a05": ["algorithm", "algoorithm", "algoritam", "algorisam", "habraac xisaabeed"],
    "a06": ["xog ururin", "dataset"],
    "a09": ["chatbot", "chat bot", "jaatbot"],
    "a11": ["habaynta luuqadda dabiiciga ah", "farsamaynta luqadda dabiiciga ah", "NLP"],
    "a12": ["turjumaad mashiin", "google translate"],
    "a14": ["aqoonsiga wejiga", "aqoonsiga wajiga"],
    "a15": ["robot", "rooboot", "roobot", "robooti"],
    "a20": ["badqabka AI", "amniga AI", "badbaadada AI"],
    "a22": ["muuqaal been abuur ah", "deep fake"],
    "c01": ["kombiyuutar", "kombuyuutar", "kumbuyuutar", "kumbiyuutar", "kambiyuutar", "kombuter", "kumbuuter"],
    "c02": ["softiweer", "softaweer", "softweer", "barnaamijka kombiyuutarka"],
    "c03": ["internet", "intarneet", "khadka internetka"],
    "c04": ["mareeg", "degel", "websaydh", "websaydhka", "bogga internetka", "barta internetka", "shabakadda internetka"],
    "c05": ["erayga sirta ah", "ereyga sirta ah", "furaha sirta ah", "lambarka sirta ah", "baasweer", "baaswoor"],
    "c06": ["kaydka xogta", "keydka xogta", "kaydka macluumaadka", "database"],
    "c07": ["amniga internetka", "ammaanka internetka", "amaanka internetka", "amniga saybarka", "amniga cyber"],
    "c08": ["jabsade", "haakar", "hakar", "tuugga internetka"],
    "c09": ["abka", "app", "aplikeeshin", "application"],
    "c10": ["xog", "macluumaad", "daata", "data"],
    "c11": ["barnaamij samayn", "koodh qorista", "programming"],
    "c13": ["sirayn", "sir xirid", "encryption"],
    "c14": ["asturnaan", "khaasnimo", "arrimaha khaaska ah", "sirta gaarka ah", "qarsoodi", "xogta gaarka ah"],
    "c15": ["taleefan gacmeed", "taleefanka gacanta", "telefoonka gacanta", "moobayl", "mobile", "mobilka"],
    "c16": ["baraha bulshada", "soshal midiya", "shabakadaha bulshada", "warbaahinta bulshada"],
    "h02": ["fayras", "feyras", "fayrus", "fayruus", "virus"],
    "h03": ["kansar", "kansarka", "cancer"],
    "h04": ["sonkorow", "macaan", "kaadi macaan", "cudurka macaanka"],
    "h05": ["dhiig kar", "dhiigkar", "dhiig karka"],
    "h06": ["antibiyootik", "antibaayootig", "antibiotic"],
    "h07": ["isbeddelka cimilada", "isbedelka cimilada", "isbaddalka cimilada"],
    "h08": ["hiddo side", "hidda side", "hidde side", "hiddo wade", "DNA"],
    "h09": ["tamarta qorraxda", "tamarta cadceedda", "awoodda qorraxda", "solar"],
    "h10": ["safmar", "saf mar", "saf caam", "cudur faafa", "masiibo caalami ah", "aafo"],
    "h11": ["qalliin", "qaliin", "qaliinka"],
    "h12": ["caafimaadka maskaxda", "caafimaadka dhimirka", "caafimaadka nafsiga ah"],
    "e01": ["isbitaal", "cisbitaal", "cusbitaal"],
    "e08": ["garoonka diyaaradaha", "gegida diyaaradaha", "gagida diyaaradaha", "madaar", "airport"],
}
if SET == "science":
    from science_refs import EXTRA, HEAD, TEXT  # noqa: F811
else:
    HEAD, TEXT = {}, {}
UPPER = {"ai": "AI", "dna": "DNA", "nlp": "NLP"}
SUFF = r"(?:['’\-]?(?:ka|ga|ha|ta|da|ku|gu|hu|tu|du|kii|gii|tii|dii|kiisa|teeda|yo|yada|yaal|ye|yaha))?"


def norm(t):
    t = re.sub(r"[\"“”]", "", t.lower().replace("’", "'")).strip(" .,;:")
    t = re.sub(r"\s*\(.*?\)\s*", " ", t)
    t = re.sub(r"[\s\-]+", " ", t).strip()
    return re.sub(r" ah$", "", t)


KEEP = {"daata", "shaaha", "sirta", "burada"}  # end in ta/ha/da but that is not an article


def base(w):
    """Drop a definite article so macmalka / macmal and xogta / xog match each other."""
    if w in KEEP:
        return w
    return w[:-2] if len(w) >= 5 and w[-2:] in ("ka", "ga", "ta", "da", "ha") else w


def stem(b):
    """Science run: allow cimilo/cimilada, meere/meeraha, xagal/xagasha and any apostrophe."""
    lit, r = b, re.escape(b)
    if len(b) >= 4 and b[-1] in "eo":
        lit, r = b[:-1], re.escape(b[:-1]) + "[eoa]"
    elif len(b) >= 5 and b[-1] == "l":
        lit, r = b[:-1], re.escape(b[:-1]) + "(?:l|sh)"
    if "'" in b:
        lit, r = max(lit.split("'"), key=len), r.replace("'", "['’‘`]?")
    return lit, r


def compile_term(t):
    parts, lits = [], []
    for w in t.split():
        if w in UPPER:
            parts.append(UPPER[w] + SUFF)
            continue
        b = base(w)
        lit, rx = stem(b) if SET == "science" else (b, re.escape(b))
        lits.append(lit)
        parts.append(rx + (r"\w{0,4}(?:['’\-](?:ka|ga|ha|ta|da|ku|gu))?" if len(b) >= 5 else SUFF))
    flags = re.I if not any(w in UPPER for w in t.split()) else 0
    pat = re.compile(r"(?<![\w])" + (r"[\s\-]*" if SET == "science" else r"[\s\-]+").join(p if flags else (p if p[:2] in ("AI", "DN", "NL") else f"(?i:{p})") for p in parts) + r"(?!\w)", flags)
    return pat, (max(lits, key=len) if lits else None)


def candidates():
    """concept id -> {term: set of where it came from}"""
    out = defaultdict(lambda: defaultdict(set))
    for line in (DATA / "answers.jsonl").read_text().splitlines():
        r = json.loads(line)
        m = "opus" if "opus" in r["model"] else "sonnet"
        a = r["answer"]
        if a["term"].strip():
            out[r["id"]][norm(a["term"])].add(m + ":main")
        for t in a["other_terms"]:
            if t.strip():
                out[r["id"]][norm(t)].add(m + ":other")
    for cid, _, en, _ in CONCEPTS:
        out[cid][norm(en)].add("english")
        for t in EXTRA.get(cid, []):
            out[cid][norm(t)].add("mined")
        for t in HEAD.get(cid, []):
            out[cid][norm(t)].add("dict")
        for t in TEXT.get(cid, []):
            out[cid][norm(t)].add("dicttext")
    return out


TERMS = sorted({t for d in candidates().values() for t in d if t})
COMPILED = [(t, *compile_term(t)) for t in TERMS]


# A site is "Somali-focused" if at least 20% of its 20 or more pages mention Somali
# places or people, and it is not a "so." language mirror of another site. Translated company and gadget sites almost never do.
CONTEXT = re.compile(r"\b(?:soomaali|somali|muqdisho|hargeysa|puntland|jubaland|garoowe|boosaaso|kismaayo|baydhabo"
                     r"|gaalkacyo|jigjiga|shabaab|xamar\b|banaadir|galmudug|hirshabeelle|burco|beledweyne)", re.I)


def work(unit):
    ctx, total = Counter(), Counter()
    n, sites, samples, docs = Counter(), defaultdict(Counter), defaultdict(list), 0
    for text, s in read(unit):
        docs += 1
        low = text.lower()
        if s:
            total[s] += 1
            ctx[s] += bool(CONTEXT.search(text))
        for t, pat, lit in COMPILED:
            if lit is not None and lit not in low:
                continue
            m = pat.search(text)
            if m:
                n[t] += 1
                if s:
                    sites[t][s] += 1
                if len(samples[t]) < 3 or (len(samples[t]) < 12 and CONTEXT.search(text)):
                    samples[t].append((s, " ".join(text[max(0, m.start() - 110): m.end() + 110].split())))
    return unit[0], docs, n, dict(sites), dict(samples), total, ctx


if __name__ == "__main__":
    docs, n, sites, samples = Counter(), defaultdict(Counter), defaultdict(Counter), defaultdict(list)
    total, ctx = Counter(), Counter()
    with Pool(11) as pool:
        for corpus, d, c, s, ex, tt, cc in pool.imap_unordered(work, chunks()):
            docs[corpus] += d
            n[corpus] += c
            total += tt
            ctx += cc
            for t, v in s.items():
                sites[t] += v
            for t, v in ex.items():
                samples[(corpus, t)] += v
    somali = {x for x in total if total[x] >= 20 and ctx[x] / total[x] >= 0.2 and not x.startswith("so.")}
    (DATA / "sites.json").write_text(json.dumps({x: [total[x], ctx[x]] for x in total}))
    (DATA / "term_sites.json").write_text(json.dumps(sites))
    print(len(total), "sites,", len(somali), "Somali-focused, holding", sum(total[x] for x in somali), "of", sum(total.values()), "pages")
    rng = random.Random(0)
    rows = []
    for cid, terms in candidates().items():
        for t, src in terms.items():
            pool_ = {}
            for site_, txt in samples[("fineweb2", t)]:
                pool_.setdefault(site_, txt)
            ex = rng.sample(sorted(pool_.items()), min(8, len(pool_)))
            rows.append({"id": cid, "term": t, "from": sorted(src), "v1_docs": n["somaliweb_v1"][t],
                         "fw2_docs": n["fineweb2"][t], "fw2_sites": len(sites[t]),
                         "somali_sites": len(sites[t].keys() & somali),
                         "somali_docs": sum(v for x, v in sites[t].items() if x in somali),
                         "somali_samples": (lambda q: rng.sample(q, min(10, len(q))))(sorted((a, b) for a, b in pool_.items() if a in somali)),
                         "other_samples": {c: (lambda q: rng.sample(q, min(6, len(q))))(sorted({b for _, b in samples[(c, t)]})) for c in ("somaliweb_v1", "wikipedia", "qor")}, "wiki": n["wikipedia"][t],
                         "qor": n["qor"][t], "samples": ex})
    (DATA / "counts.json").write_text(json.dumps({"docs": docs, "rows": rows}, ensure_ascii=False, indent=1))
    print(dict(docs), len(TERMS), "terms")

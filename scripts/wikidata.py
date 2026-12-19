"""Somali labels on Wikidata for each concept, found by exact English label."""
import json, urllib.parse, urllib.request
from pathlib import Path
from concepts import CONCEPTS
TITLE={"a17":"Generative artificial intelligence","a19":"Hallucination (artificial intelligence)","a20":"AI safety","a21":"AI alignment","a14":"Facial recognition system","a07":"Training, validation, and test data sets","a10":"Prompt engineering","a06":"Data set","a04":"Neural network (machine learning)","c08":"Hacker","c07":"Computer security","c09":"Mobile app","h05":"Hypertension","h09":"Solar power","h06":"Antibiotic","e04":"President (government title)","c04":"Website","c10":"Data"}
out={}
ids={c[0]:TITLE.get(c[0],c[2][0].upper()+c[2][1:]) for c in CONCEPTS}
L=list(ids.items())
for i in range(0,len(L),40):
    part=L[i:i+40]
    q=urllib.parse.urlencode({"action":"wbgetentities","sites":"enwiki","titles":"|".join(t for _,t in part),"props":"labels|aliases|sitelinks","languages":"so|en","sitefilter":"enwiki|sowiki","format":"json"})
    r=json.load(urllib.request.urlopen(urllib.request.Request("https://www.wikidata.org/w/api.php?"+q,headers={"User-Agent":"term-study/0.1"})))
    by={e.get("sitelinks",{}).get("enwiki",{}).get("title"):e for e in r["entities"].values()}
    for cid,t in part:
        e=by.get(t)
        out[cid]={"title":t,"found":bool(e),"so":(e or {}).get("labels",{}).get("so",{}).get("value"),"aliases":[a["value"] for a in (e or {}).get("aliases",{}).get("so",[])] if e else [],"sowiki":(e or {}).get("sitelinks",{}).get("sowiki",{}).get("title")}
Path(__file__).resolve().parent.parent.joinpath("data/wikidata.json").write_text(json.dumps(out,ensure_ascii=False,indent=1))
for k,v in out.items(): print(k,v["title"],"|",v["so"],"|",v["aliases"],"|",v["sowiki"],"" if v["found"] else "NOT FOUND")

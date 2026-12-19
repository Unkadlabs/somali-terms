"""Read each corpus in chunks as (text, website) pairs. Web and Qor are never merged."""

import json
import os
from pathlib import Path
from urllib.parse import urlparse

import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
# Folder holding web/fineweb2/0.parquet and sowiki_clean.txt. See README, "Data".
V2 = Path(os.environ.get("WEB_DATA", ROOT.parent / "SomaliWeb_v2/data/raw"))


def site(url):
    h = (urlparse(url).hostname or "").lower()
    return h[4:] if h.startswith("www.") else h


def chunks():
    """List of (corpus, path, row_group) work units."""
    out = []
    for p in sorted((ROOT / "data/somaliweb_v1").glob("*.parquet")):
        out += [("somaliweb_v1", str(p), g) for g in range(pq.ParquetFile(p).num_row_groups)]
    p = V2 / "web/fineweb2/0.parquet"
    out += [("fineweb2", str(p), g) for g in range(pq.ParquetFile(p).num_row_groups)]
    out.append(("wikipedia", str(V2 / "sowiki_clean.txt"), 0))
    out.append(("qor", str(ROOT / "data/qor/sentences.jsonl"), 0))
    return out


def read(unit):
    corpus, path, g = unit
    if corpus == "somaliweb_v1":
        t = pq.ParquetFile(path).read_row_group(g, columns=["text"])
        for x in t["text"]:
            yield x.as_py(), ""
    elif corpus == "fineweb2":
        t = pq.ParquetFile(path).read_row_group(g, columns=["text", "url"])
        for x, u in zip(t["text"], t["url"]):
            yield x.as_py(), site(u.as_py())
    elif corpus == "wikipedia":
        # Cleaned dump, one paragraph per line: counts here are paragraphs.
        for line in open(path, encoding="utf-8"):
            if line.strip():
                yield line, ""
    else:
        for line in open(path, encoding="utf-8"):
            yield json.loads(line)["text_so"], ""

#!/bin/sh
# Downloads SomaliWeb v1, the released Qor corpus and the dictionary text into data/ (not committed).
# FineWeb-2 and Wikipedia are set up by hand: see README, "Data".
set -e
cd "$(dirname "$0")/.."
B=https://huggingface.co/datasets
mkdir -p data/somaliweb_v1 data/qor data/dictionary
for f in train-00000-of-00004 train-00001-of-00004 train-00002-of-00004 train-00003-of-00004 validation; do
  curl -fL -o "data/somaliweb_v1/$f.parquet" "$B/khaledyusuf44/somaliweb-v1/resolve/main/$f.parquet"
done
curl -fL -o data/qor/sentences.jsonl "$B/unkadlabs/qor-af-soomaali/resolve/main/data/sentences.jsonl"
curl -fL -o data/dictionary/Somali-Dictionary.csv "$B/haajidheere/Somali-Dictionary/resolve/main/Somali-Dictionary.csv"
# The file is one Python list of words; join it into plain text.
python3 -I -c "import ast; t = ast.literal_eval(open('data/dictionary/Somali-Dictionary.csv', encoding='utf-8').read()); open('data/dictionary/plain.txt', 'w', encoding='utf-8').write(' '.join(t))"

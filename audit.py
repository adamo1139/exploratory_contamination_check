import os, json, re
from pathlib import Path
import pyarrow.parquet as pq

ROOT = Path(os.getenv("CHOPPER_DATA", "/media/adamo/usemka/maked/chopper_data"))
TRAIN = ROOT / "chopper_demo"
TEST = ROOT / "WikipediaRerankingMultilingual"
FILES = sorted(TRAIN.rglob("ctx_*.jsonl"))
assert len(FILES) == 15 and not any("val" in f.name for f in FILES)
OUT = Path("results")
OUT.mkdir(exist_ok=True)
words = re.compile(r"\w+").findall

def norm(text):
    return " ".join(words(text.lower()))

def rows(f):
    with f.open() as stream:
        for i, line in enumerate(stream, 1):
            yield i, json.loads(line)

def test(kind):
    for f in sorted(TEST.glob(f"*-{kind}/test*.parquet")):
        lang = f.parent.name.split("-")[0]
        for r in pq.read_table(f).to_pylist():
            yield lang, r

def prepare():
    groups = {}
    for f in FILES:
        for i, r in rows(f):
            q = r["question"]
            groups.setdefault(norm(q), [q, []])[1].append(
                [str(f.relative_to(TRAIN)), i, r["dataset"], r["row"]])
    queries = [[lang,r["_id"],r["text"]] for lang,r in test("queries")]
    assert len(queries)==24000 and len(groups)==136977
    print("Exact matches",sum(norm(q) in groups for _,_,q in queries))
    (OUT/"questions.json").write_text(json.dumps([list(groups.values()),queries],ensure_ascii=False))

if __name__=="__main__":
    prepare()

"""data/seed.json(지난 처리 내역)을 app.template.html에 넣어 index.html을 만든다."""
import json, pathlib
root = pathlib.Path(__file__).parent
seed = json.loads((root / "data/seed.json").read_text(encoding="utf-8"))
html = (root / "app.template.html").read_text(encoding="utf-8")
html = html.replace("/*SEED*/[]", json.dumps(seed, ensure_ascii=False))
(root / "index.html").write_text(html, encoding="utf-8")
print(f"index.html: seed {len(seed)} rows")

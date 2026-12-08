import sys
from pathlib import Path
from agent import review_srs, to_markdown
from extract import extract_text

if len(sys.argv) < 2:
    sys.exit("Usage: python cli.py <srs_file.md|txt|pdf|docx>")
p = Path(sys.argv[1])
report = review_srs(extract_text(p.name, p.read_bytes()))
md = to_markdown(report)
Path("reports").mkdir(exist_ok=True)
out = Path("reports") / (p.stem + "_report.md")
out.write_text(md, encoding="utf-8")
print(md)
print(f"\nSaved: {out}")
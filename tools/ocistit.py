"""Odstraní obal, který přidává náhled (artifact) do staženého index.html, a doplní noindex. Idempotentní."""
import pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
for f in sorted(R.glob("*/index.html")) + [R / "index.html"]:
    if not f.exists(): continue
    s = f.read_text(encoding="utf-8"); o = s
    if s.startswith("<!doctype html><html><head><meta charset=utf8>") and "\n" in s:
        s = s.split("\n", 1)[1]
        s = re.sub(r"\n*</body></html>\s*$", "\n", s)
    if 'name="robots"' not in s:
        s = re.sub(r"(<meta charset=[^>]*>)", r'\1\n<meta name="robots" content="noindex, nofollow">', s, count=1, flags=re.I)
    if s != o: f.write_text(s, encoding="utf-8"); print("upraveno", f.relative_to(R))

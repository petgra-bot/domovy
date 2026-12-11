"""Přepíše cesty k datům v jednotlivých srovnávačích na sdílené soubory v kořeni webu.
Kořen: domovy.json, mapa.json, foto/, guide.jpg. Každý srovnávač je o složku níž.
Spouštět opakovaně je bezpečné (idempotentní)."""
import pathlib, sys
R = pathlib.Path(__file__).resolve().parent.parent
def sub(p, pairs):
    f = R / p; s = f.read_text(encoding="utf-8"); o = s
    for a, b in pairs:
        if b in s: continue
        if a not in s: print("NENALEZENO", p, a[:60]); continue
        s = s.replace(a, b)
    if s != o: f.write_text(s, encoding="utf-8"); print("upraveno", p)
APP = [('fetch("domovy.json")', 'fetch("../domovy.json")'), ('fetch("mapa.json")', 'fetch("../mapa.json")'),
       ('d.img = d.foto_f ||', 'd.img = (d.foto_f && "../" + d.foto_f) ||'), ('src="guide.jpg"', 'src="../guide.jpg"')]
for p in ["pod-lipou/index.html", "kartografie/index.html", "svetlo/index.html"]: sub(p, APP)
sub("okruh/index.html", [('data: "full/domovy.json"', 'data: "../domovy.json"'), ('mapa: "full/mapa.json"', 'mapa: "../mapa.json"'), ('foto: "full/"', 'foto: "../"'), ('const th = f => "full/foto/"', 'const th = f => "../foto/"')])
sub("spolu/index.html", [("getJSON('full/domovy.json')", "getJSON('../domovy.json')"), ("getJSON('full/mapa.json')", "getJSON('../mapa.json')"),
     ("'full/'+d.foto_f", "'../'+d.foto_f"), ('data-src="full/guide.jpg"', 'data-src="../guide.jpg"'), ('<img src="full/guide.jpg"', '<img src="../guide.jpg"')])

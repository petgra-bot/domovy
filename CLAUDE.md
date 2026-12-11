# domovy.gratzer.cz – srovnávače domovů pro seniory (test)

Testovací web se sedmi podobami srovnávače domovů pro seniory. Slouží k proklikání na mobilu
a k výběru vzhledu. Patří k rodinnému projektu Stěhování s citem (Petr a Gabriella).
Odpovídej a piš texty česky.

## PRAVIDLO Č. 1: mobil na prvním místě (platí pro každý design webu)

Víc než 90 % návštěv je z mobilního telefonu. Každý návrh, úprava i hodnocení začíná na mobilu,
počítač je až druhý. Návrh, který na mobilu nefunguje dobře, neprochází, i když na počítači vypadá skvěle.

Kontrolní seznam před odevzdáním (každý bod ověřit snímkem v prohlížeči, ne odhadem):
- Šířky 360, 390 a 430 px: nic nepřetéká do strany, žádný vodorovný posuvník, text se nelije pod okraj.
- První obrazovka na mobilu (asi 390 × 700 px) ukáže, co stránka umí, a hlavní akci (hledání místa) bez posouvání.
- Dotykové cíle aspoň 44 × 44 px a s mezerou, odkazy v textu ne natěsno vedle sebe.
- Písmo pro čtení aspoň 16 px, kontrast aspoň 4,5 : 1 ve světlém i tmavém režimu.
- Vstupní pole mají `font-size` aspoň 16 px (jinak iPhone při psaní přibližuje stránku) a správný `inputmode`/`autocomplete`.
- Lepivé prvky (horní lišta, spodní navigace, tlačítka) nezakrývají obsah ani formulář s klávesnicí; respektují `env(safe-area-inset-*)`.
- Mapa jde ovládat prstem: posun jedním prstem neuvězní stránku, přiblížení je jasné, bublina nezakryje ovládání.
- Dlouhé seznamy se načítají po částech („Ukázat další“), stránka nemá desítky obrazovek prázdného posouvání.
- Detail domova: telefon, e-mail, navigace a web jako velká tlačítka na dosah palce.
- Rychlost na pomalém 4G: první obsah do 2,5 s, obrázky `loading="lazy"` s rozměry, žádné velké knihovny navíc.
- Tmavý režim a `prefers-reduced-motion` fungují i na mobilu.

Hodnocení: kritický hodnotitel dává známku 0–10 s hlavní vahou na mobil. Pod 7,5 → opravit a hodnotit znovu.

## Struktura

- `index.html` – rozdělovník se všemi sedmi srovnávači.
- `domovy.json`, `mapa.json`, `foto/`, `guide.jpg` – sdílená data všech srovnávačů (969 domovů z registru MPSV přes davky.cz, 410 fotek).
- `pod-lipou/`, `redakce/`, `kartografie/`, `poradna/`, `svetlo/`, `okruh/`, `spolu/` – jednotlivé srovnávače, každý ve své složce,
  data čte o úroveň výš (`../domovy.json`, `../foto/…`). Nová složka = nový srovnávač, zapsat ho i do rozdělovníku.
- `tools/cesty.py` – přepíše cesty k datům po převzetí nové verze z náhledu (artifactu). Idempotentní.
- `tools/` – skripty pro snímky a kontrolu.

## Zásady

- Web je jen test: `robots.txt` zakazuje indexování a stránky mají `noindex`. Fotky domovů jsou z jejich webů bez svolení,
  proto web nesmí do vyhledávačů. Před ostrým provozem vyžádat svolení (seznam fotek s lidmi je v projektových datech).
- Odhady odlišovat od faktů. Ceny a texty služby (Gabriella, ceník doprovodu) nevymýšlet.
- Žádná hnědá ani vínová barva. Světlý i tmavý režim.
- Hosting: GitHub Pages z větve `main`, vlastní doména v souboru `CNAME`, DNS u WEDOS (CNAME `domovy` → `petgra-bot.github.io`).

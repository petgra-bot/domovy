# Redakce (návrh A)

**Koncept:** srovnávač udělaný jako reportáž v kvalitním časopise. Úvod tvoří velká fotka Kašperských Hor v mlze
(Adam Hauner, Wikimedia Commons, CC BY 3.0, popisek s odkazy je pod fotkou i v tiráži) a lidský titulek „Kde bude našim dobře“.
Titulky jsou v písmu Brygada 1918, text v Source Sans 3 (Google Fonts, 2 rodiny). Barvy: papír a inkoust, modrý akcent,
prémiové rezidence mají tmavě tyrkysovou „přílohu“. Žádná hnědá ani vínová.

## Co umí
- První obrazovka na mobilu (390 i 360 px): fotka, titulek, perex a pole pro obec bez posouvání. Rychlé volby Kolín / Brno / Písek a „moje poloha“.
- Našeptávač obcí z `../mapa.json` (6 278 míst), výsledky jako **rejstřík**: číslovaný obsah čísla s tečkovanými vodítky ke vzdálenosti.
  Nejbližší domov má větší úvodní kartu s fotkou. 10 položek a „Ukázat dalších 10“. Přepínač Všechny / Pro seniory / Zvláštní režim.
- **Mapa k rejstříku** jako tištěná kartografie (kraje, okresy tečkovaně, řeky, názvy okresů kurzívou). Čísla v mapě = pořadí v rejstříku,
  blízké značky se slučují (+N). Klepnutí na číslo ukáže pod mapou, které domovy to jsou (bublina nic nezakrývá). Tlačítka − / +.
  Mapa nechytá posun stránky (žádné tahání prstem).
- Mapa celé ČR se všemi domovy: klepnutím kamkoli do mapy se vyhledá okolí nejbližší obce.
- **Detail na vlastní adrese `#domov/<id>`** jako krátký článek: nadtitulek, titulek, perex kurzívou, fotka s popiskem „Foto: web domova“,
  velká tlačítka Zavolat, Napsat e-mail, Web domova, Navigovat (Mapy.cz a Google Mapy). Fakta „V kostce“ v marginálii
  (na počítači boční sloupec, na mobilu rámeček) s lokátorovou mapkou. Ceník, náš měsíční přepočet (označený), čekání, zdroje, nejbližší další domovy.
  Zpět funguje tlačítkem prohlížeče i v liště a vrací na stejné místo v rejstříku. Výsledky mají také adresu (`#misto/Kolín~Kolín`).
- Prémiové rezidence: nejsou v rejstříku, mají vlastní **Přílohu** (tmavý pás, kosočtverec v mapách), seskupené podle značky, s cenou jen když je ověřená.
- Světlý i tmavý režim (přepínač + systémové nastavení, pamatuje se), `prefers-reduced-motion`.
- Bez vodorovného přetékání na 360 px, pole 17 px, cíle ≥ 44 px. Data se stahují až po vykreslení úvodu, žádné knihovny.

## Co záměrně ne
- Porovnání a ukládání domovů, kalkulačka doplatku, filtry podle ceny a kraje.
- Posouvání mapy prstem a pinch zoom (jen tlačítka − / +, aby mapa nebrala posun stránky).
- Vzdálenost je vzdušnou čarou mezi středy obcí, ne trasa.

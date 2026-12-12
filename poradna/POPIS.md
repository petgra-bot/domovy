# Poradna (návrh C)

**Koncept:** hledání vede rozhovor s poradcem. Hlavní prvek je jedna věta, která je zároveň nadpis, shrnutí i ovládání:
„Hledáte domov nejvýš **20 km** od místa **Kolín** pro blízkého, který **žije s demencí**. Důležité je, aby **měl zveřejněný ceník**.“
Každé modré slovo otevře na mobilu spodní panel s velkými volbami. U každé volby je hned vidět, kolik domovů by po její volbě zbylo.
Nad větou poradce krátce odpovídá na každou změnu („Přepočítáno: 8 domovů. To je o 9 méně.“).

## Co umí
- Čtyři otázky: vzdálenost (10/20/30/50/80 km), místo (našeptávač z 6 278 obcí a městských částí, nebo poloha telefonu),
  péče (obojí / domov pro seniory / zvláštní režim při demenci), na čem záleží (blízkost, zveřejněný ceník, fotka, menší domov do 50 lůžek, jednolůžkové pokoje).
- Počitadlo na mapě, nadpis výpisu, výpis i body v mapě se počítají z jedné funkce, takže čísla vždycky sedí (ověřeno testem: počitadlo = počet položek po rozbalení = počet bodů).
  Mapa se přiblíží na zvolený okruh, prvních 10 domovů má v mapě číslo shodné s výpisem a klepnutí na bod otevře kartičku domova.
- Výpis od nejbližšího, po 10 kusech s tlačítkem „Ukázat další“. Když nic nevychází, poradna nabídne konkrétní úpravu (např. „Rozšířit na 30 km (4 domovy)“).
- Prémiové rezidence jsou zvlášť v šafránovém bloku (3 nejbližší) a do počtu domovů se nepočítají.
- Detail na adrese `#domov/<id>`: fotka s popiskem „Foto: web domova“, druh, kapacita, cena (měsíčně, ubytování a strava za den, upozornění na starší ceník, zdroj),
  velká tlačítka Zavolat, E-mail, Web, Mapy.cz a Google Mapy a na mobilu spodní lišta Zavolat a Navigovat. Zpět funguje tlačítkem prohlížeče a vrací na stejné místo výpisu.
- Světlý a tmavý režim (podle systému i přepínačem), `prefers-reduced-motion`, poslední hledání si pamatuje.
- Náhledy fotek ve výpisu jsou zmenšené (složka `nahled/`, 192 × 192 px, asi 9 kB), velká fotka se načte až v detailu. Jediné webové písmo je Literata.

## Co záměrně neumí
- Porovnání a ukládání domovů, kalkulačku úhrady a poptávkový formulář (kontakt na Gabriellu je jen jako ukázka).
- Posouvání a přibližování mapy prstem: mapu řídí zvolená vzdálenost, takže stránka se na mobilu nikdy „nezasekne“ v mapě.
- Vzdálenost je vzdušnou čarou podle obce, ne podle přesné adresy. Domovy v Praze bez městské části mají souřadnice středu Prahy.

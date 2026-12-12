# Návrh F „Spolu“

**Koncept:** rodina vybírá domov společně. Domovy v okolí zadané obce chodí jako balíček karet a každý se zařadí do Ano, Možná nebo Vyřadit (ťuknutím na tlačítko nebo švihem do strany). Z toho vznikne rodinná nástěnka s poznámkami. Ta jde poslat sourozencům e-mailem nebo odkazem.

**Co umí**
- Pole „Kde má domov být?“ s našeptávačem obcí (podle okresu). Pak 24 nejbližších domovů, další 12 na požádání.
- Ukázkový balíček hned při otevření (`vzorek.json`, 24 kB). Plná data (`../domovy.json`, `../mapa.json`) se přednačtou, až se stránka vykreslí. Do té doby balíček ukazuje kostru karty.
- Priority („Blízko“, „Jednolůžkový pokoj“, „Zvláštní režim“…) mění pořadí karet a na kartě ukazují, co sedí, co nesedí a co domov neuvádí. Skóre v procentech nemá.
- Detail na adrese `#domov/<id>` s přilepenými tlačítky Zavolat, E-mail, Navigovat a Web. Funguje tlačítko Zpět.
- Nástěnka: na mobilu se ukazuje jedna hromádka naráz, poznámka se otevře přes „+ Poznámka“. Dál otázky na prohlídku, shrnutí pro sourozence (e-mail, sdílení, odkaz s výběrem, tisk) a import výběru z odkazu.
- Mapa 969 domovů (ťuknutím se vybere obec), kroky „Co udělat tento týden“, seznam s porovnáním až 3 domovů, prémiové rezidence zvlášť, poptávka doprovodu (Gabriella) přes e-mail.
- Světlý a tmavý režim, `prefers-reduced-motion`. Spodní lišta na mobilu se při psaní schová.

**Co záměrně neumí**
- Nic se neposílá na server. Výběr je jen v `localStorage` a sdílí se odkazem nebo e-mailem.
- Žádné CDN knihovny. Lenis pro plynulé posouvání byl odstraněn.
- Polohu domovů zná jen na úrovni obce. Ceny ukazuje jen tam, kde je uvádí ceník domova.

Soubory: `index.html` (vše v jednom), `vzorek.json` (ukázkový balíček), `foto-w.json` (šířky fotek), `assets/body.json` (body mapy), `thumb.jpg` (náhled).

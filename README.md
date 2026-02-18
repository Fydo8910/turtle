# ULTRA HYPNO PLUS 

**ULTRA HYPNO PLUS** je experimentální generativní vizuální aplikace napsaná v Pythonu pomocí modulu **turtle**.  
Vytváří hypnotické, spirálové a mechanicky působící obrazce s barevným „glitch“ efektem a interaktivním ovládáním.

Projekt je určen především pro:
- vizuální experimenty
- generativní umění
- relaxační / hypnotické animace
- studium práce s geometrií, sinusovými funkcemi a barevnými prostory (HSV)

---

##  Funkce

-  **HSV barevné přechody**
-  **Glitch efekt** (barevný posun červená / cyan)
-  **Tři různé režimy spirály** (MODE 1 / 2 / 3)
-  **Více vrstev**:
  - vnější paprsky
  - ozubené kruhy
  - centrální disk
  - hlavní spirála s orientační šipkou
  - koncový „tail swirl“
-  **Interaktivní ovládání klávesami i myší**
-  **Řízení rychlosti vykreslování**
-  **Restart bez restartu aplikace**

---

##  Náhled

> Vzhled se dynamicky mění podle režimu, rychlosti a glitch efektu.  
> Doporučeno spouštět na větší obrazovce (1100×1100).

---

##  Ovládání

| Klávesa / Akce | Funkce |
|---------------|--------|
| `1` | Režim spirály 1 (lineární) |
| `2` | Režim spirály 2 (exponenciální) |
| `3` | Režim spirály 3 (sqrt + sinus) |
| `R` | Restart kresby |
| `+` / `=` | Zrychlení animace |
| `-` | Zpomalení animace |
| `G` | Zapnutí / vypnutí glitch efektu |
| `ESC` | Ukončení aplikace |
| Klik na **RESTART** | Restart kresby |

---

##  Požadavky

- Python **3.8+**
- Standardní knihovny:
  - `turtle`
  - `math`
  - `colorsys`
  - `time`

>  Nevyžaduje žádné externí balíčky.

---

##  Spuštění

```bash
python turtlefullversion.py
````

Po spuštění se otevře okno s animací a HUDem s aktuálním stavem.

---

##  Jak to funguje (stručně)

* Vše je založeno na **polárních souřadnicích**
* Spirálové trajektorie jsou generované kombinací:

  * lineárního růstu
  * exponenciální funkce
  * odmocniny + sinusového rušení
* Barvy jsou řízené přes **HSV → RGB**
* Glitch efekt je simulovaný drobným horizontálním posunem kresby

---

##  Možnosti úprav

V horní části souboru lze snadno upravit:

* počet paprsků (`RAYS`, `DISK_RAYS`)
* velikosti a frekvence ozubených kruhů
* délku spirály a tailu
* rychlost vykreslování
* intenzitu glitch efektu

---

##  Licence

Tento projekt je určen pro **experimentální a umělecké účely**.
Použij, upravuj a remixuj dle libosti.
Autor nenese odpovědnost za hypnotizované uživatele 

---

##  Poznámka

Projekt je záměrně „over-the-top“ — cílem není optimalizace, ale vizuální efekt a plynulá animace.

Enjoy the spiral 


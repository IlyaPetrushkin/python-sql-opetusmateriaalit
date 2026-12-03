# Python ja SQL -opetusmateriaalit

Tervetuloa kolmannen opetuspäivän materiaaleihin! Tässä repositoriossa on koottuna kaikkien kolmen päivän projektit sekä ohjeet työympäristön pystyttämiseen.

## 📅 Päivän 3 agenda ja aikataulu

* **09:00 – 09:15** Päivän avaus ja kertaus: Mikä on SQL ja mihin sitä tarvitaan?
* **09:15 – 09:30** Tietokantaympäristöt ja -moottorit (SQLite, MySQL, PostgreSQL, pilvitietokannat)
* **09:30 – 10:00** Työympäristön asennus (`uv` ja projektin lataus)
* **10:00 – 10:15** ☕ *Tauko (15 min)*
* **10:15 – 11:30** Kertaus: Päivän 1 & 2 projektien läpikäynti ja harjoitukset
* **11:30 – 12:30** 🍽️ *Lounastauko ( 1 tunti)*
* **12:30 – 13:30** Päivän 3 soveltava projekti alkaa (ohjeistus + omatoiminen työskentely)
* **13:30 – 13:45** ☕ *Tauko (15 min)*
* **13:45 – 14:45** Päivän 3 projekti jatkuu (omatoiminen työskentely + ohjaus)
* **14:45 – 15:00** Päivän yhteenveto ja purku

---

## 💡 Mikä on SQL ja miksi tarvitaan tietokantamoottori?

**SQL (Structured Query Language)** on kieli, jolla hallitaan ja haetaan tietoa relaatiotietokannoista (tauluista, joissa on rivejä ja sarakkeita).

**Miksi dataa ei tallenneta vain teksti- tai Excel-tiedostoon?**
1. **Nopeus:** Tietokantamoottori löytää miljoonien rivien joukosta tiedon millisekunneissa indeksien avulla.
2. **Yhtäaikaisuus:** Useat käyttäjät ja sovellukset voivat lukea ja muokata tietoa yhtä aikaa ilman, että tiedosto korruptoituu.
3. **Tietoturva ja eheys:** Tietokanta varmistaa, että tallennettu tieto on oikeassa muodossa ja käyttäjillä on vain heille kuuluvat oikeudet.

*Huom: Jos tietokanta on tallennettu `.sql`-tiedostoksi, se on pelkkää tekstiä ja luettavissa millä tahansa tekstieditorilla. Varsinaiset tietokantatiedostot (esim. `.db` / `.sqlite`) ovat binäärimuotoisia ja vaativat tietokantamoottorin tai ohjelmakoodin niiden lukemiseen.*

### Tietokantaympäristöt pähkinänkuoressa

```text
+-------------------------------------------------------------------+

|                     SUOSITUIMMAT SQL-YMPÄRISTÖT                   |
+-----------------------+---------------------+---------------------+

| Kevyet / Paikalliset  | Perinteiset palvelin| Pilvi- & Data-      |
| (Tiedostopohjaiset)   | tietokannat (OLTP)  | varastot (OLAP)     |
+-----------------------+---------------------+---------------------+

| • SQLite              | • PostgreSQL        | • Snowflake         |
| • DuckDB              | • MySQL / MariaDB   | • Google BigQuery   |
|                       | • MS SQL Server     | • Amazon Redshift   |
+-----------------------+---------------------+---------------------+
```

---

## 🛠️ Työympäristön asennus (`uv`)

Käytämme projekteissa modernia **uv**-työkalua Python-pakettien ja virtuaaliympäristöjen hallintaan. `uv` asennetaan **globaalisti** omalle koneelle.

### 1. Asenna uv

**Windows:**
1. Avaa **PowerShell** (etsi Käynnistä-valikosta *PowerShell*).
2. Liitä ja suorita seuraava komento:
   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```
3. **Tärkeää:** Sulje PowerShell ja avaa se uudelleen, jotta asennus astuu voimaan.

**macOS ja Linux:**
1. Avaa **Terminal** (Pääte).
2. Liitä ja suorita seuraava komento:
   ```bash
   curl -LsSf https://astral.sh | sh
   ```
3. **Tärkeää:** Sulje Terminal ja avaa se uudelleen (tai suorita `source $HOME/.local/bin/env`).

*(Lisätietoja ja vaihtoehtoiset asennustavat: [uv virallinen dokumentaatio](https://astral.sh))*

### 2. Lataa kurssimateriaalit koneellesi

**Vaihtoehto A: Git-komennolla (suositus)**
Avaa terminaali siinä kansiossa, johon haluat tallentaa projektit, ja suorita:

```bash
git clone https://github.com
cd python-sql-opetusmateriaalit
```

**Vaihtoehto B: Lataa ZIP-tiedostona (jos sinulla ei ole Gitiä tai GitHub-tiliä)**
1. Mene tämän repositorion etusivulle.
2. Klikkaa oikeasta yläkulmasta vihreää **`<> Code`** -painiketta.
3. Valitse valikosta **`Download ZIP`**.
4. Pura ladattu ZIP-tiedosto omalle koneellesi ja avaa kansio editorissa (esim. VS Code).


---

## 📂 Projektit (Klikkaa avataksesi ohjeet)

Jokaisen päivän kansiosta löytyy oma `README.md`-tiedosto, jossa on tarkat ohjeet projektin ajamiseen ja tehtäviin.

1. **[Päivä 1: Ensimmäisen päivän projekti](./Ensimmaisen_paivan_projekti_loppuversio)** – *SQLite-perusteet ja turvalliset kyselyt*
2. **[Päivä 2: Toisen päivän projekti](./Toisen_paivan_projekti_loppuversio)** – *MySQL, salasanojen hajautus (hashing) ja salaus*
3. **[Päivä 3: Kolmannen päivän projekti](./Kolmannen_paivan_projekti_loppuversio)** – *Päivän 3 soveltava projekti (CSV/JSON-työnkulut)*

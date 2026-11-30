# Kolmannen päivän projekti: SQL ja tietojen turvallinen käsittely

Tässä paikallisesti ajettavassa harjoituksessa kerrataan SQLite-yhteys ja
opitaan neljä asiaa:

1. SQL-arvojen välittäminen parametreina SQL-injektion torjumiseksi.
2. Salasanojen tallentaminen bcrypt-tiivisteenä, ei selvätekstinä.
3. Palautettavissa olevan muistiinpanon salaaminen Fernetillä.
4. CSV- ja JSON-tiedostojen lukeminen SQLiteen ja kyselytuloksen vienti
   molempiin tiedostomuotoihin.

Harjoitus käyttää vain paikallista SQLite-tietokantaa. Erillistä MySQL- tai
MongoDB-palvelinta ei tarvita. Esimerkkiaineisto ja demotunnukset ovat
keinotekoisia — älä käytä omia tai oikeiden käyttäjien salasanoja.

## Projektin tiedostot

- `main.py` sisältää SQLite-, bcrypt-, Fernet- ja CSV/JSON-esimerkit.
- `movies.csv` ja `movies.json` ovat samansisältöiset pienet esimerkkiaineistot.
- `pyproject.toml` määrittää riippuvuudet; `uv.lock` lukitsee niiden versiot.
- `.gitignore` jättää paikallisen avaimen ja ajossa syntyvät tietokanta- ja
  vientitiedostot pois jaetuista tiedostoista.
- `output/` ja `.local/` syntyvät ohjelman ensimmäisellä ajolla.

## 1. Tarkista uv

Jos uv on asennettu ensimmäistä päivää varten, tarkista se terminaalissa:

```text
uv --version
```

Jos komentoa ei löydy, katso [uv:n asennusohjeet kaikille käyttöjärjestelmille](https://docs.astral.sh/uv/getting-started/installation/).

## 2. Avaa projekti ja asenna paketit

1. Pura opettajalta saatu ZIP-tiedosto.
2. Avaa VS Codessa purettu `Kolmannen_paivan_projekti_loppuversio`-kansio.
   Valitse juuri se kansio, jonka sisällä `main.py` ja `pyproject.toml` ovat.
3. Avaa **Terminal → New Terminal**.
4. Suorita:

```text
uv sync
```

uv luo projektille oman `.venv`-ympäristön ja asentaa bcryptin ja
Fernet-salauksen toteuttavan cryptography-kirjaston.

## 3. Tuo CSV ja aja harjoitus

Suorita projektin terminaalissa:

```text
uv run main.py
```

Oletuksena ohjelma lukee `movies.csv`-tiedoston, tallentaa sen sisällön
SQLite-tietokannan `movies`-tauluun ja hakee parametrisoidulla kyselyllä vuoden
2000 tai sitä uudempia elokuvia. Tulos tallentuu `output/`-kansioon sekä CSV-
että JSON-muodossa.

## 4. Tuo JSON

Kokeile samaa työnkulkua JSON-lähtöaineistolla:

```text
uv run main.py json
```

Ohjelma lukee `movies.json`-tiedoston ja tallentaa kyselyn tulokset
`movies_from_json_export.csv`- ja `movies_from_json_export.json`-tiedostoiksi.
Tarkastele tiedostoja VS Codessa tai tekstieditorissa.

Ohjelma korvaa SQLite-taulun `movies` rivit valitulla lähtöaineistolla joka
ajolla. Demokäyttäjän salasana pysyy tietokannassa tiivisteenä. Tulostiedostot
ja tietokanta luodaan projektin `output/`-kansioon.

## 5. Tutki turvallista SQL-kyselyä

Tiedoston `main.py` kyselyssä on parametripaikka:

```python
connection.execute(
    """
    SELECT id, title, year
    FROM movies
    WHERE year >= ?
    ORDER BY year
    """,
    (2000,),
)
```

SQLite käsittelee arvon `2000` datana, ei osana SQL-koodia. Käytä tätä mallia
aina, kun kyselyyn liitetään muuttuva arvo. Älä rakenna kyselyä f-stringillä,
`+`-merkeillä tai muulla tekstin yhdistelyllä.

**MySQL-yhteydessä** vastaava paikkamerkki on `%s`:

```python
cursor.execute(
    "SELECT id, title, year FROM movies WHERE year >= %s",
    (2000,),
)
```

Älä aja tuntemattomia tai tuhoavia SQL-esimerkkejä. SQL-injektiota voi tutkia
turvallisesti omassa testitietokannassa vertaamalla kyselytekstin rakennetta
parametrien käyttöön.

## 6. Tutki bcrypt-salasanatiivistettä

Ohjelma luo ensimmäisellä ajolla keinotekoisen käyttäjän `student_demo`.
Salasanasta muodostetaan bcrypt-tiiviste `bcrypt.hashpw`-funktiolla ja
satunnaisella suolalla. Kirjautumisen tarkistus tehdään
`bcrypt.checkpw`-funktiolla. Ohjelma tulostaa, että demoon kuuluva oikea
salasana hyväksytään ja väärä salasana hylätään.

Tiivistettä ei voi palauttaa alkuperäiseksi salasanaksi. Siksi salasanat
yleensä **tiivistetään**, ei salata Fernetillä. Älä koskaan säilytä oikeita
salasanoja lähdekoodissa tai tietokannassa selvätekstinä. Esimerkin
`demo-only-password` on vain kiinteä, keinotekoinen testiarvo.

## 7. Tutki Fernet-salausta ja avainta

Fernetillä salattu demomuistiinpano voidaan palauttaa luettavaan muotoon vain
oikealla salaisella avaimella. Ohjelma luo ensimmäisellä ajolla avaimen
`.local/fernet.key`-tiedostoon ja käyttää sitä myöhemmillä ajoilla uudelleen.
Salausteksti on tietokannassa, mutta avainta ei tallenneta tietokantaan.

**Älä poista tai jaa `.local/fernet.key`-tiedostoa.** Jos avain katoaa,
aiemmin salattua tietoa ei voi enää avata. Tässä esimerkissä avain ja
tietokanta ovat samalla kehityskoneella vain oppimisen helpottamiseksi.
Oikeassa järjestelmässä salausavain tallennetaan erilliseen, suojattuun
salaisuuksien hallintaan eikä samaan paikkaan salatun datan kanssa.

Fernet-salaus on tarkoitettu datalle, joka täytyy myöhemmin palauttaa
alkuperäiseen muotoonsa. Se ei ole salasanojen tallennustapa.

## 8. Tarkastele SQLite-tietokantaa

Tietokanta löytyy polusta `output/day3_demo.db`. Voit avata sen
[DB Browser for SQLite](https://sqlitebrowser.org/) -ohjelmassa:

1. Valitse **Open Database** ja avaa `output/day3_demo.db`.
2. Avaa **Browse Data** ja valitse `movies`- tai `demo_users`-taulu.
3. `demo_users.password_hash` sisältää bcrypt-tiivisteen, ei salasanaa.
   `encrypted_note` sisältää Fernet-salaustekstin.

## Mitä harjoituksen jälkeen osaat?

- Avata SQLite-yhteyden ja suorittaa kyselyn parametreilla.
- Erottaa salasanatiivisteen palautettavissa olevasta salauksesta.
- Lukea CSV- tai JSON-aineiston ja tallentaa sen SQLite-tauluun.
- Viedä kyselytuloksen CSV- ja JSON-tiedostoksi.
- Tunnistaa, että MySQL käyttää SQL-parametreissa `%s`-merkkiä ja SQLite `?`-merkkiä.

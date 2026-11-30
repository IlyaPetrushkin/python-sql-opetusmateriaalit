# Ensimmäisen päivän projekti: elokuvat CSV:stä SQLiteen

Tässä projektissa luetaan elokuvatiedot CSV-tiedostosta, tallennetaan ne
SQLite-tietokantaan Pandasilla ja viedään tietokannan sisältö uudeksi
CSV-tiedostoksi. Ohjelma tekee myös SQL-kyselyn, jolla näytetään viisi
korkeimmin arvosteltua elokuvaa.

## Projektin tiedostot

- `main.py` sisältää ajettavan Python-ohjelman.
- `Top_rated_movies1.csv` on ohjelman lähtöaineisto.
- `pyproject.toml` kertoo uv:lle projektin Python-vaatimuksen ja Pandas-riippuvuuden.
- `uv.lock` lukitsee riippuvuuksien versiot. Se syntyy ensimmäisellä `uv sync` -ajolla.
- `elokuvaDB.db` ja `mun_elokuvat.csv` syntyvät, kun ohjelma ajetaan.

## 1. Asenna uv

Asenna uv omalle käyttäjätilillesi. Valitse oman käyttöjärjestelmäsi ohje
[uv:n viralliselta asennussivulta](https://docs.astral.sh/uv/getting-started/installation/).

Asennuksen jälkeen sulje terminaali, avaa se uudelleen ja tarkista asennus:

```text
uv --version
```

Komennon pitäisi tulostaa uv:n versionumero. Jos komentoa ei löydy, katso
asennussivun ohjeet PATH-ongelmien ratkaisemiseen.

## 2. Pura projekti ja avaa sen kansio

Pura opettajalta saamasi ZIP-tiedosto ensin tavalliseksi kansioksi. Avaa
purettu `Ensimmaisen_paivan_projekti_loppuversio`-kansio VS Codessa:

1. Valitse VS Codessa **File → Open Folder...** (Windows/Linux) tai
   **File → Open...** (macOS).
2. Valitse purettu projektikansio. Avaa juuri se kansio, jossa `main.py` ja
   `pyproject.toml` näkyvät.
3. Avaa VS Codessa **Terminal → New Terminal**. Terminaalin pitäisi avautua
   projektikansioon.

Voit halutessasi tarkistaa kansion komennolla `ls` macOS/Linuxissa tai
`dir` Windows PowerShellissä. Listassa pitäisi näkyä `main.py` ja
`Top_rated_movies1.csv`.

## 3. Asenna projektin Python ja paketit

Suorita VS Coden terminaalissa:

```text
uv sync
```

uv luo tähän projektiin oman `.venv`-virtuaaliympäristön ja asentaa Pandasin.
Se käyttää sopivaa Python-versiota tai lataa sen tarvittaessa. Tämä asennus
ei vaikuta muiden projektien paketteihin.

## 4. Aja ohjelma

Suorita samassa projektikansiossa:

```text
uv run main.py
```

Ohjelma kertoo, montako elokuvaa luettiin ja tallennettiin, ja näyttää
terminaalissa viisi korkeimmin arvosteltua elokuvaa.

## 5. Katso tulokset

Ohjelma luo projektikansioon kaksi tiedostoa:

- `elokuvaDB.db` sisältää SQLite-tietokannan ja `elokuvat`-taulun.
- `mun_elokuvat.csv` sisältää tietokantaan tallennetut elokuvat.

Voit avata CSV-tiedoston VS Codessa, taulukkolaskentaohjelmassa tai
tekstieditorissa. Tietokannan sisältöä voi tarkastella esimerkiksi
[DB Browser for SQLite](https://sqlitebrowser.org/) -ohjelmalla.

Ohjelman voi ajaa uudelleen samalla komennolla. Tällöin `elokuvat`-taulu
korvataan lähtö-CSV:n tiedoilla ja tulos-CSV päivitetään.

## Mitä ohjelmassa tapahtuu?

1. `pandas.read_csv` lukee lähtöaineiston DataFrame-taulukoksi.
2. `DataFrame.to_sql` tallentaa taulukon SQLiteen nimellä `elokuvat`.
3. `pandas.read_sql_query` lukee saman `elokuvat`-taulun takaisin ja suorittaa
   erillisen SQL-kyselyn viiden parhaan arvion hakemiseksi.
4. `DataFrame.to_csv` tallentaa tietokantataulun sisällön
   `mun_elokuvat.csv`-tiedostoon.

Taulun nimi on kaikissa vaiheissa sama: `elokuvat`. Näin SQL-kysely lukee
juuri sen taulun, johon CSV:n tiedot tallennettiin.

## 6. Kokeile Pandas- ja SQL-kyselyitä

Seuraavissa harjoituksissa tehdään sama haku ensin Pandasilla ja sitten SQL:llä.
SQL-kysely suoritetaan SQLite-tietokantaan `pd.read_sql_query`-funktiolla.
Vertaa, miten sama ajatus kirjoitetaan kahdella tavalla ja millainen tulos
terminaaliin tulostuu.

Lisää yksi kerrallaan alla olevista esimerkeistä `main.py`-tiedostossa olevan
`# HARJOITUKSET`-otsikon alle, `main`-funktion sisään. Tiedostossa on jo
vastaavat kommentoidut esimerkit mallina. Poista käyttämästäsi Python-koodista
rivien alussa olevat kommenttimerkit (`#`) ja jätä sisennys ennalleen.
Suorita jokaisen kokeilun jälkeen:

```text
uv run main.py
```

### 6.1 Suodata korkeat arvosanat

#### Vaihtoehto 1: Pandas Pythonissa

`loc` valitsee elokuvat, joiden arvosana on vähintään 8.5, ja näyttää vain
nimen ja arvosanan. `sort_values` järjestää arvosanat suurimmasta pienimpään.
`head(10)` ottaa listan ensimmäiset kymmenen riviä.

```python
high_rated = (
    movies.loc[movies["vote_average"] >= 8.5, ["title", "vote_average"]]
    # Järjestä arvosanan mukaan suurimmasta pienimpään.
    .sort_values("vote_average", ascending=False)
    # Ota järjestetyistä tuloksista ensimmäiset kymmenen.
    .head(10)
)
print("\nHarjoitus 6.1 – Pandas: elokuvat, joiden arvosana on vähintään 8.5")
print(high_rated.to_string(index=False))
```

#### Vaihtoehto 2: SQL Python-ohjelmasta

Tämä SQL suoritetaan Python-koodista SQLite-tietokantaan:

```python
with closing(sqlite3.connect(DATABASE_FILE)) as connection:
    high_rated = pd.read_sql_query(
        """
        SELECT title, vote_average
        FROM elokuvat
        WHERE vote_average >= 8.5
        ORDER BY vote_average DESC
        LIMIT 10
        """,
        connection,
    )
print("\nHarjoitus 6.1 – SQL: elokuvat, joiden arvosana on vähintään 8.5")
print(high_rated.to_string(index=False))
```

`WHERE` vastaa tässä Pandasin suodatusta, `ORDER BY` järjestää tulokset ja
`LIMIT` rajaa ne kymmeneen.

#### Vaihtoehto 3: pelkkä SQL DB Browser for SQLite -ohjelmassa

Tämä vaihtoehto ei vaadi Python-koodia. Ensin aja ohjelma kerran komennolla
`uv run main.py`, jotta projektikansioon syntyy `elokuvaDB.db` ja siihen
`elokuvat`-taulu.

1. Avaa DB Browser for SQLite.
2. Valitse **Open Database** ja avaa projektikansiosta tiedosto
   `elokuvaDB.db`.
3. Avaa **Execute SQL** -välilehti.
4. Liitä alla oleva SQL-kysely kyselykenttään ja paina **Run** (▶).
5. Tulokset näkyvät kyselykentän alla olevassa tulostaulukossa.

```sql
SELECT title, vote_average
FROM elokuvat
WHERE vote_average >= 8.5
ORDER BY vote_average DESC
LIMIT 10;
```

Tämä on sama kysely kuin Python-esimerkissä, mutta ilman Pythonin
`pd.read_sql_query`-kutsua. SQL suoritetaan suoraan SQLite-tietokantaa vasten.

### 6.2 Etsi elokuvia nimen perusteella

Pandas:

```python
toy_story = movies.loc[
    movies["title"].str.contains("Toy Story", case=False, na=False),
    ["title", "release_date", "vote_average"],
].sort_values("release_date")
print('\nHarjoitus 6.2 – Pandas: "Toy Story" -elokuvat')
print(toy_story.to_string(index=False))
```

Sama haku SQL:llä:

```python
with closing(sqlite3.connect(DATABASE_FILE)) as connection:
    toy_story = pd.read_sql_query(
        """
        SELECT title, release_date, vote_average
        FROM elokuvat
        WHERE title LIKE '%Toy Story%'
        ORDER BY release_date
        """,
        connection,
    )
print('\nHarjoitus 6.2 – SQL: "Toy Story" -elokuvat')
print(toy_story.to_string(index=False))
```

Pandas hakee tekstin osumaa `str.contains`-funktiolla. SQL:ssä `LIKE` ja
prosenttimerkit tarkoittavat, että hakusana voi olla nimen missä tahansa osassa.

### 6.3 Laske vuosittainen keskiarvo ja elokuvien määrä

Pandas:

```python
yearly = (
    movies.assign(year=pd.to_datetime(movies["release_date"]).dt.year)
    .groupby("year", as_index=False)
    .agg(
        average_rating=("vote_average", "mean"),
        movie_count=("title", "size"),
    )
    .sort_values("year")
)
yearly["average_rating"] = yearly["average_rating"].round(3)
print("\nHarjoitus 6.3 – Pandas: elokuvien keskiarvo ja määrä vuosittain")
print(yearly.to_string(index=False))
```

Sama laskenta SQL:llä:

```python
with closing(sqlite3.connect(DATABASE_FILE)) as connection:
    yearly = pd.read_sql_query(
        """
        SELECT
            CAST(substr(release_date, 1, 4) AS INTEGER) AS year,
            ROUND(AVG(vote_average), 3) AS average_rating,
            COUNT(*) AS movie_count
        FROM elokuvat
        GROUP BY year
        ORDER BY year
        """,
        connection,
    )
print("\nHarjoitus 6.3 – SQL: elokuvien keskiarvo ja määrä vuosittain")
print(yearly.to_string(index=False))
```

Tässä `groupby` ja SQL:n `GROUP BY` ryhmittelevät elokuvat julkaisuvuoden
mukaan. `mean` ja `AVG` laskevat arvosanojen keskiarvon, `size` ja `COUNT(*)`
laskevat elokuvien määrän. SQL:n `substr` poimii vuoden päivämäärän alusta.

Poista tai kommentoi edellinen harjoitus ennen seuraavan kokeilemista, jos
käytät samoja muuttujanimiä. Kyselyt eivät muuta lähtö-CSV-tiedostoa.

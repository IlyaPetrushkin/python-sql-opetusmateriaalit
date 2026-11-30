# Toisen päivän projekti: yhteys MySQL-tietokantaan

Tässä projektissa Python muodostaa yhteyden paikalliseen MySQL-palvelimeen
`mysql-connector-python`-kirjastolla. Yhteyden asetukset luetaan `.env`-tiedostosta,
ja ohjelma listaa valitun tietokannan taulut.

> Tämä projekti tarvitsee käynnissä olevan MySQL-palvelimen. Pelkkä uv tai
> SQLite-tietokanta ei riitä. MySQL-palvelinta ei sisälly ZIP-pakettiin.

## Projektin tiedostot

- `src/pythonsql_data26/main.py` muodostaa yhteyden ja tulostaa tietokannan taulut.
- `src/pythonsql_data26/db/mysql_connection.py` lukee yhteysasetukset ja avaa
  MySQL-yhteyden.
- `.env.example` on esimerkkipohja paikalliselle `.env`-asetustiedostolle.
- `.gitignore` estää `.env`-salaisuuksien, virtuaaliympäristön ja Pythonin
  välimuistitiedostojen jakamisen.
- `pyproject.toml` määrittää projektin ja sen riippuvuudet.
- `uv.lock` lukitsee riippuvuuksien versiot eri koneilla toistettavaa asennusta varten.

## 1. Varmista uv:n asennus

Jos asensit uv:n ensimmäisen päivän projektia varten, voit jatkaa seuraavaan
vaiheeseen. Muussa tapauksessa asenna uv oman käyttöjärjestelmäsi virallisella
[asennusohjeella](https://docs.astral.sh/uv/getting-started/installation/).

Tarkista asennus terminaalissa:

```text
uv --version
```

## 2. Asenna ja käynnistä MySQL-palvelin

Asenna **MySQL Community Server** oman käyttöjärjestelmäsi ohjeella. Valitse
MySQLin viralliselta [lataussivulta](https://dev.mysql.com/downloads/mysql/)
käyttöjärjestelmääsi ja laitteesi suoritinta vastaava asennuspaketti.

### Windows 10/11

1. Avaa [MySQL Installer for Windows](https://dev.mysql.com/downloads/installer/).
2. Lataa Community-asennusohjelma (`.msi`) ja käynnistä se.
3. Jos asennusohjelma kysyy asennustyyppiä, valitse **Developer Default**.
   Se asentaa MySQL Serverin ja MySQL Workbenchin. Jos tätä valintaa ei ole,
   asenna [MySQL Server](https://dev.mysql.com/downloads/mysql/) ja
   [MySQL Workbench](https://dev.mysql.com/downloads/workbench/) erikseen.
4. Valitse palvelimen määrityksissä **Standalone MySQL Server**. Säilytä
   TCP/IP-yhteys käytössä ja porttina `3306`.
5. Valitse tarjottu suositeltu tunnistautumistapa ja aseta root-käyttäjälle
   salasana. Kirjoita salasana muistiin omaan talteen — älä lisää sitä
   projektitiedostoon.
6. Jätä **Configure MySQL Server as a Windows Service** valituksi ja käynnistä
   palvelin asetusten lopuksi.
7. Varmista, että MySQL-palvelu näkyy käynnissä. Käynnistä tarvittaessa
   **MySQL80** Windowsin Services-sovelluksesta.

MySQL Workbench käynnistyy Windowsin Käynnistä-valikosta. Sitä käytetään
myöhemmin harjoitustietokannan ja käyttäjän luomiseen.

### macOS

1. Avaa [MySQL Community Server -lataussivu](https://dev.mysql.com/downloads/mysql/).
2. Valitse macOS ja lataa `.dmg`-asennuspaketti. Valitse oikea suoritin:
   **ARM 64-bit** Apple Silicon -Macille (M-sarja) tai **x86_64** Intel-Macille.
   Tarkista Macin malli valikosta **Apple → About This Mac**.
3. Avaa ladattu `.dmg`, käynnistä sen `.pkg`-asennusohjelma ja seuraa ohjeita.
   Aseta root-käyttäjälle salasana ja säilytä se omassa tallessa.
4. Avaa **System Settings → MySQL** ja valitse **Start MySQL Server**, jos
   palvelin ei käynnistynyt asennuksessa.
5. Lataa [MySQL Workbench for macOS](https://dev.mysql.com/downloads/workbench/)
   ja asenna sen `.dmg`-paketista. Tarvitset Workbenchin seuraavassa kohdassa
   annettuja tietokannan luontiohjeita varten.

### Ubuntu Linux

Avaa terminaali ja suorita:

```sh
sudo apt update
sudo apt install mysql-server
sudo systemctl enable --now mysql
systemctl status mysql --no-pager
```

Tilan pitäisi olla `active (running)`. Tarkista, että MySQL vastaa:

```sh
sudo mysql -e "SELECT VERSION();"
```

Ubuntussa paikallinen ylläpitäjä kirjautuu MySQL:ään yleensä `sudo mysql`
-komennolla ilman erillistä root-salasanaa. Tässä harjoituksessa luomme
erillisen salasanallisen käyttäjän Python-ohjelmaa varten. Graafista
Workbenchiä ei tarvita — tietokannan voi luoda seuraavassa kohdassa suoraan
MySQL-komentoriviltä.

Lisätietoja Ubuntun tavasta asentaa palvelin on
[Ubuntu Serverin MySQL-ohjeessa](https://ubuntu.com/server/docs/how-to/databases/install-mysql/).

### Huomio XAMPPista

XAMPP voi vaikuttaa helpolta, mutta se sisältää nykyisin **MariaDB:n, ei
MySQL Serveriä**. Lisäksi XAMPPin virallisella lataussivulla on Windows- ja
Linux-paketit mutta ei vastaavaa ajantasaista macOS-asennuspakettia. Jotta
kaikilla opiskelijoilla olisi sama varsinainen tietokantapalvelin ja yhteys
vastaisi harjoituksen MySQL-tavoitetta, käytä tämän ohjeen MySQL-asennusta.

XAMPPin tiedot voi tarkistaa [viralliselta lataussivulta](https://www.apachefriends.org/download.html)
ja [Linuxin usein kysytyistä kysymyksistä](https://www.apachefriends.org/faq_linux.html).

Varmista, että MySQL-palvelin on käynnissä. Windowsissa ja macOS:ssa käytät
asennuksen aikana määrittämääsi root-salasanaa tietokannan luomiseen.
Ubuntussa käytät ylläpitäjänä `sudo mysql` -komentoa. Root-salasanaa tai muita
ylläpitäjän tunnuksia ei kirjoiteta projektin koodiin eikä jaeta ZIPissä.

## 3. Luo harjoitustietokanta ja taulu

Suorita seuraavat SQL-komennot oman käyttöjärjestelmäsi tavalla.

**Windows ja macOS:** avaa MySQL Workbench ja muodosta yhteys asennuksen
yhteydessä määritetyllä root-käyttäjällä. Avaa SQL-välilehti, liitä kaikki
alla olevat komennot ja paina salama-kuvaketta (**Execute**).

**Ubuntu:** avaa MySQL-komentorivi:

```sh
sudo mysql
```

Liitä seuraavat SQL-komennot MySQL-kehotteeseen. Vaihda esimerkkisalasanan
tilalle oma salasana. Käytä samaa salasanaa myöhemmin projektin `.env`-tiedostossa.
SQL-komennoissa käyttäjän osoite `127.0.0.1` vastaa projektin `.env`-asetuksen
`MYSQL_HOST=127.0.0.1`.

```sql
CREATE DATABASE testdb;

CREATE USER 'python_student'@'127.0.0.1'
IDENTIFIED BY 'VAIHDA_TAMA_OMAAN_SALASANAAN';

GRANT SELECT ON testdb.* TO 'python_student'@'127.0.0.1';

USE testdb;

CREATE TABLE movies (
    id INT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    release_year INT
);

INSERT INTO movies (id, title, release_year) VALUES
(1, 'Toy Story', 1995),
(2, 'Finding Nemo', 2003),
(3, 'Inside Out', 2015);
```

Ubuntussa poistu MySQL-komentoriviltä komennolla:

```sql
exit
```

Jos komento ilmoittaa, että tietokanta tai käyttäjä on jo olemassa, älä luo
toista samannimistä. Pyydä tarvittaessa opettajalta apua tai käytä aiemmin
luotua vastaavaa harjoitustietokantaa.

## 4. Avaa projekti ja luo oma `.env`

Pura ZIP-tiedosto ja avaa VS Codessa kansio, jossa `pyproject.toml` näkyy.
Avaa siitä terminaali (**Terminal → New Terminal**).

Kopioi asetuspohja `.env`-tiedostoksi projektin juureen:

macOS/Linux:

```sh
cp .env.example .env
```

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Avaa `.env` ja tarkista asetukset. Muuta `MYSQL_PASSWORD` samaksi salasanaksi,
joka asetettiin `CREATE USER` -komennossa. Jos käytit eri käyttäjän tai
tietokannan nimeä, päivitä myös `MYSQL_USER` tai `MYSQL_DATABASE`.

Älä lähetä tai julkaise `.env`-tiedostoa. Se sisältää henkilökohtaisen
tietokantasalasanasi. ZIPissä on vain turvallinen `.env.example`-pohja.

## 5. Asenna Python-riippuvuudet

Suorita projektikansion terminaalissa:

```text
uv sync
```

uv luo projektille oman `.venv`-ympäristön ja asentaa MySQL-ajurin sekä
`.env`-tiedoston lukemiseen tarvittavan paketin.

## 6. Aja ohjelma ja tarkista tulos

Suorita:

```text
uv run toisen-paivan-projekti
```

Odotettu tuloste sisältää esimerkiksi:

```text
MySQL-yhteys onnistui. Tietokannan 'testdb' taulut:
- movies
```

Ohjelma listaa tietokannassa olevat taulut. Se ei lisää, muuta eikä poista
tietokannan tietoja.

## Miten yhteys muodostetaan?

1. `main.py` kutsuu `get_connection()`-funktiota.
2. `mysql_connection.py` lukee `.env`-asetukset `python-dotenv`-kirjaston avulla.
3. `mysql.connector.connect(...)` muodostaa yhteyden MySQL-palvelimeen.
4. `SHOW TABLES` pyytää valitun tietokannan taulujen nimet.
5. Ohjelma sulkee kyselykursorin ja tietokantayhteyden.

### Jos yhteys ei onnistu

- **Puuttuva asetus:** varmista, että `.env` on projektin juuressa eikä sen nimi
  ole esimerkiksi `.env.txt`.
- **Access denied:** tarkista `MYSQL_USER` ja `MYSQL_PASSWORD` sekä SQL:ssä
  luomasi käyttäjä.
- **Can't connect / connection refused:** tarkista, että MySQL-palvelin on
  asennettu ja käynnissä. Varmista myös `MYSQL_HOST` ja `MYSQL_PORT`.
- **Unknown database:** varmista, että tietokanta `testdb` luotiin ja
  `MYSQL_DATABASE` vastaa sen nimeä.

Virheilmoitus tulostuu terminaaliin; tarkista se ennen asetusten muuttamista.

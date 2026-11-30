import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parent
INPUT_CSV = PROJECT_DIR / "Top_rated_movies1.csv"
DATABASE_FILE = PROJECT_DIR / "elokuvaDB.db"
OUTPUT_CSV = PROJECT_DIR / "mun_elokuvat.csv"
TABLE_NAME = "elokuvat"


def main() -> None:
    movies = pd.read_csv(INPUT_CSV)
    print(f"Luettiin CSV-tiedostosta {len(movies)} elokuvaa.")

    with closing(sqlite3.connect(DATABASE_FILE)) as connection:
        with connection:
            movies.to_sql(TABLE_NAME, connection, if_exists="replace", index=False)
            saved_movies = pd.read_sql_query(
                f"SELECT * FROM {TABLE_NAME}",
                connection,
            )
            top_rated_movies = pd.read_sql_query(
                f"""
                SELECT title, release_date, vote_average
                FROM {TABLE_NAME}
                ORDER BY vote_average DESC
                LIMIT 5
                """,
                connection,
            )

    saved_movies.to_csv(OUTPUT_CSV, index=False)

    print(f"Tallennettiin {len(saved_movies)} elokuvaa SQLite-tauluun '{TABLE_NAME}'.")
    print(f"Kaikki elokuvat vietiin CSV-tiedostoon: {OUTPUT_CSV.name}")
    print("\nViisi korkeimmin arvosteltua elokuvaa:")
    print(top_rated_movies.to_string(index=False))

    # HARJOITUKSET: kopioi README:n vastaava Pandas- tai SQL-esimerkki tähän
    # kohtaan (tämän funktion sisään) ja poista rivien alusta kommenttimerkit.
    # Aja sitten ohjelma komennolla: uv run main.py
    #
    # Pandas-harjoitus: valitse arvosanaltaan vähintään 8.5 olevat elokuvat.
    # loc suodattaa rivit ehdon mukaan ja valitsee näytettävät sarakkeet.
    # high_rated = (
    #     movies.loc[movies["vote_average"] >= 8.5, ["title", "vote_average"]]
    #     # Järjestä arvosanan mukaan suurimmasta pienimpään.
    #     .sort_values("vote_average", ascending=False)
    #     # Ota järjestetyistä tuloksista ensimmäiset kymmenen.
    #     .head(10)
    # )
    # print("\nHarjoitus 6.1 – Pandas: elokuvat, joiden arvosana on vähintään 8.5")
    # print(high_rated.to_string(index=False))
    #
    # SQL-vastine:
    # with closing(sqlite3.connect(DATABASE_FILE)) as connection:
    #     high_rated = pd.read_sql_query(
    #         """
    #         SELECT title, vote_average
    #         FROM elokuvat
    #         WHERE vote_average >= 8.5
    #         ORDER BY vote_average DESC
    #         LIMIT 10
    #         """,
    #         connection,
    #     )
    # print("\nHarjoitus 6.1 – SQL: elokuvat, joiden arvosana on vähintään 8.5")
    # print(high_rated.to_string(index=False))
    #
    # Kolmas vaihtoehto: aja pelkkä SQL DB Browser for SQLite -ohjelmassa.
    # Avaa elokuvaDB.db, valitse Execute SQL ja suorita tämä kysely:
    # SELECT title, vote_average
    # FROM elokuvat
    # WHERE vote_average >= 8.5
    # ORDER BY vote_average DESC
    # LIMIT 10;
    #
    # Pandas: etsi elokuvat, joiden nimessä on "Toy Story".
    # toy_story = movies.loc[
    #    movies["title"].str.contains("Toy Story", case=False, na=False),
    #    ["title", "release_date", "vote_average"],
    # ].sort_values("release_date")
    #print('\nHarjoitus 6.2 – Pandas: "Toy Story" -elokuvat')
    #print(toy_story.to_string(index=False))
    #
    # SQL-vastine:
    # with closing(sqlite3.connect(DATABASE_FILE)) as connection:
    #     toy_story = pd.read_sql_query(
    #         """
    #         SELECT title, release_date, vote_average
    #         FROM elokuvat
    #         WHERE title LIKE '%Toy Story%'
    #         ORDER BY release_date
    #         """,
    #         connection,
    #     )
    # print('\nHarjoitus 6.2 – SQL: "Toy Story" -elokuvat')
    # print(toy_story.to_string(index=False))
    #
    # Pandas: laske elokuvien määrä ja keskiarvo julkaisuvuosittain.
    # yearly = (
    #     movies.assign(year=pd.to_datetime(movies["release_date"]).dt.year)
    #     .groupby("year", as_index=False)
    #     .agg(
    #         average_rating=("vote_average", "mean"),
    #         movie_count=("title", "size"),
    #     )
    #     .sort_values("year")
    # )
    # yearly["average_rating"] = yearly["average_rating"].round(3)
    # print("\nHarjoitus 6.3 – Pandas: elokuvien keskiarvo ja määrä vuosittain")
    # print(yearly.to_string(index=False))
    #
    # SQL-vastine:
    # with closing(sqlite3.connect(DATABASE_FILE)) as connection:
    #     yearly = pd.read_sql_query(
    #         """
    #         SELECT
    #             CAST(substr(release_date, 1, 4) AS INTEGER) AS year,
    #             ROUND(AVG(vote_average), 3) AS average_rating,
    #             COUNT(*) AS movie_count
    #         FROM elokuvat
    #         GROUP BY year
    #         ORDER BY year
    #         """,
    #         connection,
    #     )
    # print("\nHarjoitus 6.3 – SQL: elokuvien keskiarvo ja määrä vuosittain")
    # print(yearly.to_string(index=False))


if __name__ == "__main__":
    main()

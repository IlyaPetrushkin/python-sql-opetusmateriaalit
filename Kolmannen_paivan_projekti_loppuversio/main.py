import argparse
import csv
import json
import os
import sqlite3
from pathlib import Path

import bcrypt
from cryptography.fernet import Fernet


PROJECT_DIR = Path(__file__).resolve().parent
DATABASE_DIR = PROJECT_DIR / "output"
DATABASE_PATH = DATABASE_DIR / "day3_demo.db"
LOCAL_DIR = PROJECT_DIR / ".local"
FERNET_KEY_PATH = LOCAL_DIR / "fernet.key"
MOVIE_FIELDS = ("id", "title", "year")


def load_movies_from_csv(path: Path) -> list[dict[str, int | str]]:
    with path.open(encoding="utf-8", newline="") as file:
        return [
            {"id": int(row["id"]), "title": row["title"], "year": int(row["year"])}
            for row in csv.DictReader(file)
        ]


def load_movies_from_json(path: Path) -> list[dict[str, int | str]]:
    with path.open(encoding="utf-8") as file:
        movies = json.load(file)
    return [
        {"id": int(movie["id"]), "title": movie["title"], "year": int(movie["year"])}
        for movie in movies
    ]


def load_or_create_fernet() -> Fernet:
    LOCAL_DIR.mkdir(exist_ok=True)
    try:
        with FERNET_KEY_PATH.open("xb") as file:
            file.write(Fernet.generate_key())
        if os.name == "posix":
            FERNET_KEY_PATH.chmod(0o600)
    except FileExistsError:
        pass
    return Fernet(FERNET_KEY_PATH.read_bytes())


def create_tables(connection: sqlite3.Connection) -> None:
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS demo_users (
            username TEXT PRIMARY KEY,
            password_hash BLOB NOT NULL,
            encrypted_note TEXT NOT NULL
        )
        """
    )
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            year INTEGER NOT NULL
        )
        """
    )


def save_demo_user(connection: sqlite3.Connection, fernet: Fernet) -> None:
    existing_user = connection.execute(
        "SELECT username FROM demo_users WHERE username = ?",
        ("student_demo",),
    ).fetchone()
    if existing_user:
        return

    demo_password = b"demo-only-password"
    password_hash = bcrypt.hashpw(demo_password, bcrypt.gensalt())
    encrypted_note = fernet.encrypt(
        b"This is fictional demo data, not a real secret."
    ).decode("ascii")
    connection.execute(
        """
        INSERT INTO demo_users (username, password_hash, encrypted_note)
        VALUES (?, ?, ?)
        """,
        ("student_demo", password_hash, encrypted_note),
    )


def import_movies(
    connection: sqlite3.Connection,
    movies: list[dict[str, int | str]],
) -> None:
    connection.execute("DELETE FROM movies")
    connection.executemany(
        "INSERT INTO movies (id, title, year) VALUES (?, ?, ?)",
        [
            (movie["id"], movie["title"], movie["year"])
            for movie in movies
        ],
    )


def export_movies(
    movies: list[dict[str, int | str]],
    csv_path: Path,
    json_path: Path,
) -> None:
    with csv_path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=MOVIE_FIELDS)
        writer.writeheader()
        writer.writerows(movies)

    with json_path.open("w", encoding="utf-8") as file:
        json.dump(movies, file, ensure_ascii=False, indent=2)
        file.write("\n")


def run_demo(input_format: str) -> None:
    if input_format == "csv":
        source_path = PROJECT_DIR / "movies.csv"
        imported_movies = load_movies_from_csv(source_path)
    else:
        source_path = PROJECT_DIR / "movies.json"
        imported_movies = load_movies_from_json(source_path)

    fernet = load_or_create_fernet()
    DATABASE_DIR.mkdir(exist_ok=True)
    with sqlite3.connect(DATABASE_PATH) as connection:
        create_tables(connection)
        save_demo_user(connection, fernet)
        import_movies(connection, imported_movies)

        # Bind values as parameters; never build a query with f-strings.
        connection.row_factory = sqlite3.Row
        rows = connection.execute(
            """
            SELECT id, title, year
            FROM movies
            WHERE year >= ?
            ORDER BY year
            """,
            (2000,),
        ).fetchall()
        demo_user = connection.execute(
            """
            SELECT password_hash, encrypted_note
            FROM demo_users
            WHERE username = ?
            """,
            ("student_demo",),
        ).fetchone()

    exported_movies = [dict(row) for row in rows]
    csv_output = DATABASE_DIR / f"movies_from_{input_format}_export.csv"
    json_output = DATABASE_DIR / f"movies_from_{input_format}_export.json"
    export_movies(exported_movies, csv_output, json_output)

    assert demo_user is not None
    correct_password_works = bcrypt.checkpw(
        b"demo-only-password",
        demo_user["password_hash"],
    )
    wrong_password_rejected = not bcrypt.checkpw(
        b"incorrect-password",
        demo_user["password_hash"],
    )
    decrypted_note = fernet.decrypt(
        demo_user["encrypted_note"].encode("ascii")
    ).decode("utf-8")

    print(f"Tuotiin {len(imported_movies)} elokuvaa tiedostosta {source_path.name}.")
    print("Parametrisoitu kysely: vuoden 2000 tai sitä uudemmat elokuvat")
    for movie in exported_movies:
        print(f"- {movie['year']}: {movie['title']}")
    print(f"\nOikea demotunnuksen salasana hyväksyttiin: {correct_password_works}")
    print(f"Väärä demotunnuksen salasana hylättiin: {wrong_password_rejected}")
    print(f"Fernet-salattu demomuistiinpano: {decrypted_note}")
    print(f"\nCSV-vienti: {csv_output.relative_to(PROJECT_DIR)}")
    print(f"JSON-vienti: {json_output.relative_to(PROJECT_DIR)}")
    print(f"Tietokanta: {DATABASE_PATH.relative_to(PROJECT_DIR)}")
    print(f"Paikallinen Fernet-avain: {FERNET_KEY_PATH.relative_to(PROJECT_DIR)}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Harjoittele SQLitea, bcryptia, Fernet-salausta ja CSV/JSON-dataa."
    )
    parser.add_argument(
        "input_format",
        choices=("csv", "json"),
        nargs="?",
        default="csv",
        help="Tuotavan esimerkkiaineiston muoto (oletus: csv).",
    )
    args = parser.parse_args()
    run_demo(args.input_format)


if __name__ == "__main__":
    main()

from contextlib import closing

from mysql.connector import Error

from pythonsql_data26.db.mysql_connection import get_connection


def main() -> None:
    try:
        with closing(get_connection()) as connection:
            database_name = connection.database
            with closing(connection.cursor()) as cursor:
                cursor.execute("SHOW TABLES")
                tables = cursor.fetchall()
    except ValueError as error:
        raise SystemExit(str(error)) from error
    except Error as error:
        raise SystemExit(
            f"MySQL-yhteyden muodostus tai kysely epäonnistui: {error}"
        ) from error

    if not tables:
        print(
            f"MySQL-yhteys tietokantaan '{database_name}' onnistui, "
            "mutta tietokannassa ei ole tauluja."
        )
        return

    print(f"MySQL-yhteys onnistui. Tietokannan '{database_name}' taulut:")
    for (table_name,) in tables:
        print(f"- {table_name}")


if __name__ == "__main__":
    main()

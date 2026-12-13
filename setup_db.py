import os
import mysql.connector
from db_config import get_db_config


def setup_database():
    """Create the Typhoon database, tables, and seed words from schema.sql."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    schema_path = os.path.join(script_dir, "schema.sql")

    with open(schema_path, "r", encoding="utf-8") as schema_file:
        schema_sql = schema_file.read()

    db_name = get_db_config(include_database=True)["database"]
    server_config = get_db_config(include_database=False)

    connection = None
    cursor = None
    try:
        connection = mysql.connector.connect(**server_config)
        cursor = connection.cursor()

        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}`;")
        cursor.execute(f"USE `{db_name}`;")

        for statement in schema_sql.split(";"):
            stmt = statement.strip()
            if not stmt:
                continue
            upper_stmt = stmt.upper()
            if upper_stmt.startswith("CREATE DATABASE") or upper_stmt.startswith("USE "):
                continue
            cursor.execute(stmt)

        connection.commit()
        cursor.execute("SELECT COUNT(*) FROM words;")
        word_count = cursor.fetchone()[0]
        print(f"Database '{db_name}' is ready ({word_count} words available).")
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    setup_database()

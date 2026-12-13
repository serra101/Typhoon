import mysql.connector
from random import sample
from db_config import get_db_config


def fetch_words_from_db():
    connection = None
    cursor = None
    try:
        connection = mysql.connector.connect(**get_db_config())
        cursor = connection.cursor()

        fetch_query = "SELECT word FROM words;"
        cursor.execute(fetch_query)
        results = cursor.fetchall()

        words = [row[0] for row in results]
        return words
    except mysql.connector.Error as e:
        print(f"Database error: {e}")
        return []
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()

def fetch_random_text():
    words_collection = fetch_words_from_db()
    if len(words_collection) < 31:
        raise ValueError("Not enough words in the database to generate text.")
    word_count = 31
    random_words = sample(words_collection, word_count)
    new_text = ' '.join(random_words)
    return new_text



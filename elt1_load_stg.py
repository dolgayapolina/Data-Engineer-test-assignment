from db_config import get_connection, get_cursor
from get_data import get_data


def load_stg(posts, connection, cursor):
    insert_sql = """
            INSERT INTO STG ("userID", "post_id", "title", "body")
            VALUES (%s, %s, %s, %s)
        """

    for post in posts:
        cursor.execute(insert_sql, (
            post['userId'],
            post['id'],
            post['title'],
            post['body']
        ))
    connection.commit()


if __name__ == "__main__":
    connection = get_connection()
    cursor = get_cursor(connection)
    posts = get_data()
    load_stg(posts, connection, cursor)
    cursor.close()
    connection.close()

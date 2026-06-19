from get_data import get_data
from db_config import get_connection, get_cursor


def create_table(connection, cursor):
    create_table = '''
        CREATE TABLE IF NOT EXISTS STG(
        "userID" int4 NOT NULL,
        "post_id" int4 NOT NULL,
        "title" varchar NOT NULL,
        "body" varchar NOT NULL,
        CONSTRAINT stg_pk PRIMARY KEY ("userID", "post_id")
        )
    '''
    cursor.execute(create_table)
    connection.commit()


def main():
    try:
        connection = get_connection()
        cursor = get_cursor(connection)
        create_table(connection, cursor)


        cursor.close()
        connection.close()
    except Exception as e:
        print(f"Ошибка подключения: {e}")


if __name__ == "__main__":
    main()

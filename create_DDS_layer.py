from db_config import get_connection, get_cursor


def create_hubs(connection, cursor):
    # Создание таблиц хабов – хранят бизнес-ключи userID - id пользователя и id - поста
    create_table_Users = '''
            CREATE TABLE IF NOT EXISTS hubs_users (
            "userID" int4 NOT NULL,
            CONSTRAINT userID_pk PRIMARY KEY ("userID")
            )
        '''
    create_table_posts = '''
        CREATE TABLE IF NOT EXISTS hubs_posts (
            "post_id" int4 NOT NULL, 
            CONSTRAINT id_pk PRIMARY KEY ("post_id")
            )
    '''
    cursor.execute(create_table_Users)
    cursor.execute(create_table_posts)
    connection.commit()


def create_links(connection, cursor):
    # Создание таблиц, связывающих хабы
    create_table_links = '''
        CREATE TABLE IF NOT EXISTS links (
        "userID" int4 NOT NULL, 
        "post_id" int4 NOT NULL, 
        CONSTRAINT links_pk PRIMARY KEY ("userID", "post_id"), 
        CONSTRAINT fk_links_user_post FOREIGN KEY ("post_id") REFERENCES hubs_posts("post_id") ON DELETE CASCADE ON UPDATE CASCADE,
        CONSTRAINT fk_links_user_ID FOREIGN KEY ("userID") REFERENCES hubs_users("userID") ON DELETE CASCADE ON UPDATE CASCADE
        )
    '''
    cursor.execute(create_table_links)
    connection.commit()


def create_satellites(connection, cursor):
    # Создается таблица с описательными атрибутами title и body
    create_table_satellites = '''
        CREATE TABLE IF NOT EXISTS satellites_post (
        "post_id" int4 NOT NULL, 
        "title" varchar NOT NULL, 
        "body" varchar NOT NULL,
        CONSTRAINT sat_pk PRIMARY KEY ("post_id"), 
        CONSTRAINT fk_sats_post_id FOREIGN KEY ("post_id") REFERENCES hubs_posts("post_id") ON DELETE CASCADE ON UPDATE CASCADE 
        )
    '''
    cursor.execute(create_table_satellites)
    connection.commit()


def main():
    try:
        connection = get_connection()
        cursor = get_cursor(connection)

        create_hubs(connection, cursor)

        create_links(connection, cursor)

        create_satellites(connection, cursor)
        cursor.close()
        connection.close()
    except Exception as e:
        print(f"Ошибка подключения: {e}")


if __name__ == "__main__":
    main()

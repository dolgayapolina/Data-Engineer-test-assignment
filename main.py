import psycopg2
from db_config import get_connection, get_cursor
from get_data import get_data

# Импортируем функции из ваших файлов
from create_STG_layer import create_table
from create_DDS_layer import create_hubs, create_links, create_satellites

from elt1_load_stg import load_stg
from elt2_load_dds import load_dds

connection = get_connection()
cursor = get_cursor(connection)

try:
    # STG
    create_table(connection, cursor)
    # DDS
    create_hubs(connection, cursor)
    create_links(connection, cursor)
    create_satellites(connection, cursor)

    # загрузка данных их API
    posts = get_data()
    load_stg(posts, connection, cursor)

    load_dds(connection, cursor)

    cursor.close()
    connection.close()

except Exception as e:
    print(f"Ошибка подключения: {e}")

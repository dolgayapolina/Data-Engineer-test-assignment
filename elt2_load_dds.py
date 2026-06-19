def load_dds(connection, cursor):
    cursor.execute('SELECT "userID", "post_id", "title", "body" FROM STG;')
    rows = cursor.fetchall()

    for userID, id, title, body in rows:
        add_user = '''
            INSERT INTO hubs_users ("userID")
            SELECT %s
            WHERE NOT EXISTS (
                SELECT 1 FROM hubs_users WHERE "userID" = %s
            );
        '''

        cursor.execute(add_user, (userID, userID))

        add_post_id = '''
            INSERT INTO hubs_posts ("post_id")
            SELECT %s
            WHERE NOT EXISTS (
                SELECT 1 FROM hubs_posts WHERE "post_id" = %s
            );
        '''
        cursor.execute(add_post_id, (id, id))

        add_lins = '''
            INSERT INTO links ("userID", "post_id")
            SELECT %s, %s
            WHERE NOT EXISTS (
                SELECT 1 FROM links WHERE "userID" = %s AND "post_id" = %s
            );
        '''

        cursor.execute(add_lins, (userID, id, userID, id))

        add_sat = '''
            INSERT INTO satellites_post ("post_id", title, body)
            VALUES (%s, %s, %s);
        '''

        cursor.execute(add_sat, (id, title, body))

    connection.commit()

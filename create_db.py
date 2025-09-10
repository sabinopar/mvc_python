import sqlite3

database = 'libreria.db'
create_table = 'dbscript.sql'
try:
    with sqlite3.connect(database) as conn:
        print(f"Opened SQLite database with version {sqlite3.sqlite_version} successfully.")
        with open(create_table, 'r') as sql_file:
            # legge ed esegue uno script esterno sql
            conn.executescript(sql_file.read())
            conn.commit()

except sqlite3.OperationalError as e:
    print(e)

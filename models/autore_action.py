from models.autore import Autore
from connection import Connection

def read_autore_per_nome(nome):
    conn = Connection.getConnectionInstance()
    cursor = conn.cursor()

    cursor = conn.execute("select * from autore where nome='"+nome+"'")
    autore_arr = []
    for row in cursor:
            autore = Autore(row[0], row[1], row[2], row[3])
            autore_arr.append(autore)
    cursor.close()
    return autore_arr



def read_autori():
    conn = Connection.getConnectionInstance()

    cursor = conn.cursor()

    cursor.execute("select * from autore")
    cursor_list = cursor.fetchall()
    autore_arr = []
    for row in cursor_list:
            autore = Autore(row[0], row[1], row[2], row[3])
            autore_arr.append(autore)
    cursor.close()
    print("Sono nel model")
    return autore_arr

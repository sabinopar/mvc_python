from flask import Flask
from views import autore_v
import sqlite3
from connection import Connection
from flask import render_template

app = Flask(__name__)
DATABASE = 'libreria.db'

try:
    with sqlite3.connect(DATABASE, check_same_thread=False) as sqliteConnection:
        Connection(sqliteConnection)

except Exception as e:
    print(e)


@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html')

@app.route('/autori', methods=['GET', 'POST'])
def lista_autori():

    print("Sono in lista_autori")
    autori_l = autore_v.lista_autori()
    return render_template('autori.html', autore=autori_l)

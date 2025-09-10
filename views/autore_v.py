from flask import Flask
from controllers import autore_c

def lista_autori():
    print("Sono nella view")
    return autore_c.autore_controller()

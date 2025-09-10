class Autore():

    def __init__(self, id, nome, cognome, paese):
        self._id = 0
        self._nome = nome
        self._cognome = cognome
        self._paese = paese

    def get_id(self):
        return self._id

    def set_id(self, value):
        self._id = value

    def get_nome(self):
        return self._nome

    def set_nome(self, value):
        self._nome = value

    def get_cognome(self):
        return self._cognome

    def set_cognome(self, value):
        self._cognome = value

    def get_paese(self):
        return self._paese

    def set_paese(self, value):
        self._paese = value

class Libro():

    def __init__(self, id, titolo, casa_editrice, num_pagine, autore_id, anno_uscita, ISBN):
        self._id = 0
        self._titolo = titolo
        self._casa_editrice = casa_editrice
        self._num_pagine = num_pagine
        self._autore_id = autore_id
        self._anno_uscita = anno_uscita
        self._ISBN = ISBN

    def get_id(self):
        return self._id

    def set_id(self, value):
        self._id = value

    def get_titolo(self):
        return self._titolo

    def set_titolo(self, value):
        self._titolo = value

    def get_casa_editrice(self):
        return self._casa_editrice

    def set_casa_editrice(self, value):
        self._casa_editrice = value

    def get_num_pagine(self):
        return self._num_pagine

    def set_num_pagine(self, value):
        self._num_pagine = value

    def get_autore_id(self):
        return self._autore_id

    def set_autore_id(self, value):
        self._autore_id = value

    def get_anno_uscita(self):
        return self._anno_uscita

    def set_anno_uscita(self, value):
        self._anno_uscita = value

    def get_ISBN(self):
        return self._ISBN

    def set_ISBN(self, value):
        self._ISBN = value


DROP TABLE libro;
DROP TABLE autore;


CREATE TABLE IF NOT EXISTS libro (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titolo text NOT NULL,
    casa_editrice text NOT NULL,
    num_pagine INT,
    autore_id INT NOT NULL,
    anno_uscita int,
    ISBN NUMERIC NOT NULL,
    FOREIGN KEY (autore_id)
    REFERENCES autore (id)
);

CREATE TABLE IF NOT EXISTS autore (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome text,
    cognome text NOT NULL,
    paese text
);


INSERT INTO autore (nome, cognome, paese)
VALUES('Isacc', 'Asimov', 'USA');

INSERT INTO autore (nome, cognome, paese)
VALUES('Valerio', 'Evangelisti', 'Italia');

INSERT INTO libro (titolo, casa_editrice, num_pagine, autore_id, anno_uscita, ISBN)
VALUES("La fine dell'eternità", 'Modadori', 252, 1, 1955,9788804414513);

from contextlib import closing 
from getpass import getpass 
from pathlib import Path 
import sqlite3

from werkzeug.security import generate_password_hash

DB_PATH = Path (__file__).with_name("portail.sqlite3")

if __name__ == "__main__":
    identifiant = input("Identifiant du salarié: ").strip()
    mot_de_passe = getpass("Mot de passe: ")

    if not identifiant or not mot_de_passe:
        raise SystemExit ("Id et mot de passe obligatoires")

    with closing(sqlite3.connect(DB_PATH)) as db, db:
        db.execute("""
            create table if not exists salaries(
                id integer primary key,
                identifiant text not null unique,
                password_hash text not null
            )
        """)
        db.execute(
            "insert into salaries (identifiant, password_hash) values (?, ?)",
            (identifiant, generate_password_hash(mot_de_passe)),
        )

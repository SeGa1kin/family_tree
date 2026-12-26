"""Подключение к существующей базе RED Database / Firebird."""
import os
from pathlib import Path
import fdb


def connect_db():

    path = Path(__file__).parent / 'database' / 'database.fdb'

    return fdb.connect(
        dsn='localhost/3050:' + str(path),
        user='SYSDBA',
        password='masterkey',
        charset='UTF8'
    )
import sqlite3

class DBConnection():
    sql: sqlite3.Connection
    cur: sqlite3.Cursor

    def __init__(self):
        self.sql = sqlite3.connect("test.db")
        self.sql.row_factory = sqlite3.Row
        self.cur = self.sql.cursor()

    def __del__(self):
        self.sql.commit()
        self.sql.close()
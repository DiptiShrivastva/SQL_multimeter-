from pydantic import BaseModel

from helper.dbconnection import DBConnection


class Multimeter(BaseModel):
    id: int | None = None
    name: str = ""

    @staticmethod
    def Exists(conn: DBConnection, id: int):
        if (
            conn.cur.execute("SELECT * FROM multimeters WHERE id = ?", (id,)).fetchone()
            != None
        ):
            return True
        else:
            return False
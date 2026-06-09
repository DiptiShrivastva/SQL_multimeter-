from fastapi import APIRouter, HTTPException
from helper.dbconnection import DBConnection
from starlette import status

from mods.multimeter import Multimeter
from mods.sensordata import SensorData

router = APIRouter(prefix="/multimeter", tags=["multimeter"])


@router.get("/all")
def get_multimeter():
    conn = DBConnection()

    result = conn.cur.execute("select * from multimeters")
    return result.fetchall()


@router.get("/{id}")
def get_multimeter(id: int):
    conn = DBConnection()

    multimeter = conn.cur.execute(
        "SELECT * FROM multimeters WHERE id = ? LIMIT 1", (id,)
    )
    multimeter_data = conn.cur.fetchone()
    if multimeter_data:
        return multimeter_data
    else:
        return HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Multimeter not found."
        )


@router.post("/")
def create_multimeter(m: Multimeter):
    conn = DBConnection()
    result = conn.cur.execute("INSERT INTO multimeters (name) VALUES (?)", (m.name,))
    return {"id": result.lastrowid, "name": m.name, "status": "ok"}


@router.delete("/{id}")
def delete_multimeter(id: int):
    conn = DBConnection()
    result = conn.cur.execute("DELETE FROM multimeters where id = ?", (id,))
    return {"status": "ok"}


@router.put("/")
def update_multimeter(m: Multimeter):
    if m.id == None:
        return HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Multimeter requires an id"
        )

    if m.name == "":
        return HTTPException(status_code=status.HTTP_400_BAD_REQUEST)

    conn = DBConnection()
    result = conn.cur.execute(
        "UPDATE multimeters SET name = ? WHERE id = (?)", (m.name, m.id)
    )

    if result.rowcount < 1:
        return HTTPException(status_code=500, detail="Failed to update multimeter")
    else:
        return conn.cur.execute(
            "SELECT * FROM multimeters WHERE id = ?", (m.id,)
        ).fetchone()
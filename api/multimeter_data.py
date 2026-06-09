from typing import List
from fastapi import APIRouter, HTTPException
from helper.dbconnection import DBConnection

from mods.sensordata import SensorData
from mods.multimeter import Multimeter

router = APIRouter(prefix="/multimeter/data", tags=["multimeter"])

@router.get("/{id}/{time_from}/{time_to}")
def get_sensordata(id: int, time_from: int, time_to: int):
    conn = DBConnection()

    if not Multimeter.Exists(conn, id):
        return HTTPException(status_code=404, detail="Multimeter not found")

    result = conn.cur.execute(
        "SELECT * FROM sensor_data WHERE multimeter_id = ? AND timestamp BETWEEN ? AND ?",
        (id, time_from, time_to),
    )

    return result.fetchall()

@router.post("/{id}/data/")
def create_sensordata(id: int, s: List[SensorData]):
    conn = DBConnection()

    print("id:", id)

    if not Multimeter.Exists(conn, id):
        return HTTPException(status_code=404, detail="Multimeter not found")

    result = conn.cur.executemany(
        "INSERT INTO sensor_data"
        "(multimeter_id, timestamp, value)"
        "VALUES (?, ?, ?)",
        [(id, data.timestamp, data.value) for data in s],
    )

    if result.rowcount != len(s):
        return HTTPException(status_code=500, detail="Failed to insert sensor data")

    return {"status": "ok"}

@router.delete("/{id}/{time_from}/{time_to}")
def delete_sensordata_range(id: int, time_from: int, time_to: int):
    conn = DBConnection()

    if not Multimeter.Exists(conn, id):
        return HTTPException(status_code=404, detail="Multimeter not found")

    result = conn.cur.execute(
        "DELETE FROM sensor_data WHERE multimeter_id = ? AND timestamp BETWEEN ? AND ?",
        (id, time_from, time_to),
    )
    return {"status": "ok"}
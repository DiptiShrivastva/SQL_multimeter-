from pydantic import BaseModel


class SensorData(BaseModel):
    id: int | None = None
    timestamp: int = 0
    value: float = 0
    multimeter_id: int | None = None
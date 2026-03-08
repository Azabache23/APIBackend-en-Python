from pydantic import BaseModel
from typing import Optional

class ClienteSchema(BaseModel):
    id: Optional[str] = None
    nombre: str
    ubicacion: str
    nif: str

    class Config:
        from_attributes = True
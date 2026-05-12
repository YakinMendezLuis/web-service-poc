from pydantic import BaseModel
from typing import List


class MedicineCreateSchema(BaseModel):
    clave: str
    lote: str
    descripcion: str
    cantidad: int


class MedicineSchema(MedicineCreateSchema):
    id: str


class InventoryResponse(BaseModel):
    inventario_medicamentos: List[MedicineSchema]

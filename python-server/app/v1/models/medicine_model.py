import uuid
from dataclasses import dataclass, field


@dataclass
class MedicineModel:
    clave: str
    lote: str
    descripcion: str
    cantidad: int
    id: str = field(default_factory=lambda: str(uuid.uuid4()))

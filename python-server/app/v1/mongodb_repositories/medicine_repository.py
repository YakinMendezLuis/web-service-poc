from typing import List, Optional
from app.v1.models.medicine_model import MedicineModel


class MedicineRepository:
    def __init__(self):
        self._db: List[MedicineModel] = [
            MedicineModel(
                "P-500-TAB",
                "MX-2024-001",
                "Paracetamol 500mg, Caja con 20 tabletas",
                120,
            ),
            MedicineModel(
                "A-875-CAP",
                "MX-2024-042",
                "Amoxicilina 875mg, Frasco con 10 cápsulas",
                45,
            ),
        ]

    def get_all(self) -> List[MedicineModel]:
        return self._db

    def get_by_id(self, item_id: str) -> Optional[MedicineModel]:
        return next((item for item in self._db if item.id == item_id), None)

    def create(self, medicine: MedicineModel) -> MedicineModel:
        self._db.append(medicine)
        return medicine

    def update(self, item_id: str, data: dict) -> Optional[MedicineModel]:
        medicine = self.get_by_id(item_id)
        if medicine:
            for key, value in data.items():
                setattr(medicine, key, value)
        return medicine

    def delete(self, item_id: str) -> bool:
        medicine = self.get_by_id(item_id)
        if medicine:
            self._db.remove(medicine)
            return True
        return False

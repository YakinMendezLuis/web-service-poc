import os
import httpx
from typing import List, Dict, Any, Optional
from fastapi import HTTPException, status
from app.v1.models.medicine_model import MedicineModel
from app.v1.schemas.medicine_schema import MedicineCreateSchema
from app.v1.mongodb_repositories.medicine_repository import MedicineRepository
from app.v1.exceptions.custom_errors import JavaServerConnectionError


class InventoryService:
    def __init__(self, repository: MedicineRepository):
        self.repository = repository
        self.java_server_url = os.getenv("JAVA_SERVER_URL", "http://localhost:8080")

    def get_all(self) -> List[MedicineModel]:
        return self.repository.get_all()

    def get_by_id(self, item_id: str) -> MedicineModel:
        medicine = self.repository.get_by_id(item_id)
        if not medicine:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Medicamento no encontrado",
            )
        return medicine

    def create(self, data: MedicineCreateSchema) -> MedicineModel:
        medicine = MedicineModel(**data.model_dump())
        return self.repository.create(medicine)

    def update(self, item_id: str, data: MedicineCreateSchema) -> MedicineModel:
        medicine = self.repository.update(item_id, data.model_dump())
        if not medicine:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Medicamento no encontrado",
            )
        return medicine

    def delete(self, item_id: str) -> None:
        success = self.repository.delete(item_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Medicamento no encontrado",
            )

    async def fetch_java_inventory(self) -> Dict[str, Any]:
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.java_server_url}/api/v1/medicines", timeout=5.0
                )
                response.raise_for_status()
                return response.json()
        except httpx.RequestError as exc:
            raise JavaServerConnectionError(str(exc))

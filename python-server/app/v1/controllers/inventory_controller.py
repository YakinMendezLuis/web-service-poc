from fastapi import APIRouter, Depends, status
from app.v1.schemas.medicine_schema import (
    InventoryResponse,
    MedicineSchema,
    MedicineCreateSchema,
)
from app.v1.services.inventory_service import InventoryService
from app.v1.mongodb_repositories.medicine_repository import MedicineRepository

router = APIRouter()
repository_instance = MedicineRepository()


def get_inventory_service() -> InventoryService:
    return InventoryService(repository_instance)


@router.get("", response_model=InventoryResponse)
def get_inventory(service: InventoryService = Depends(get_inventory_service)):
    medicines = service.get_all()
    return {"inventario_medicamentos": [med.__dict__ for med in medicines]}


@router.get("/fetch-java")
async def fetch_java(service: InventoryService = Depends(get_inventory_service)):
    datos_java = await service.fetch_java_inventory()
    return {"origen": "Servidor Java (Spring Boot)", "datos_recibidos": datos_java}


@router.get("/{item_id}", response_model=MedicineSchema)
def get_medicine(
    item_id: str, service: InventoryService = Depends(get_inventory_service)
):
    return service.get_by_id(item_id).__dict__


@router.post("", response_model=MedicineSchema, status_code=status.HTTP_201_CREATED)
def create_medicine(
    payload: MedicineCreateSchema,
    service: InventoryService = Depends(get_inventory_service),
):
    return service.create(payload).__dict__


@router.put("/{item_id}", response_model=MedicineSchema)
def update_medicine(
    item_id: str,
    payload: MedicineCreateSchema,
    service: InventoryService = Depends(get_inventory_service),
):
    return service.update(item_id, payload).__dict__


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_medicine(
    item_id: str, service: InventoryService = Depends(get_inventory_service)
):
    service.delete(item_id)

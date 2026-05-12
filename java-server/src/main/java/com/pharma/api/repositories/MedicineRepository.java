package com.pharma.api.repositories;

import com.pharma.api.entities.Medicine;
import org.springframework.stereotype.Repository;

import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

@Repository
public class MedicineRepository {
    private final List<Medicine> db = new ArrayList<>();

    public MedicineRepository() {
        db.add(new Medicine(UUID.randomUUID().toString(), "I-400-TAB",
                "Ibuprofeno 400mg, Caja con 10 tabletas", "JV-2024-001", 300));
        db.add(new Medicine(UUID.randomUUID().toString(), "M-850-TAB",
                "Metformina 850mg, Caja con 30 tabletas", "JV-2024-002", 150));
        db.add(new Medicine(UUID.randomUUID().toString(), "D-100-CAP",
                "Diclofenaco 100mg, Caja con 20 cápsulas", "JV-2024-088", 80));
    }

    public List<Medicine> findAll() {
        return new ArrayList<>(db);
    }

    public Optional<Medicine> findById(String id) {
        return db.stream().filter(m -> m.getId().equals(id)).findFirst();
    }

    public Medicine save(Medicine medicine) {
        db.add(medicine);
        return medicine;
    }

    public Medicine update(String id, Medicine updatedData) {
        Optional<Medicine> existing = findById(id);
        if (existing.isPresent()) {
            Medicine medicine = existing.get();
            medicine.setClave(updatedData.getClave());
            medicine.setDescription(updatedData.getDescription());
            medicine.setLot(updatedData.getLot());
            medicine.setQuantity(updatedData.getQuantity());
            return medicine;
        }
        return null;
    }

    public boolean delete(String id) {
        return db.removeIf(m -> m.getId().equals(id));
    }
}

package com.pharma.api.controllers;

import com.pharma.api.dto.MedicineDTO;
import com.pharma.api.services.MedicineService;
import lombok.RequiredArgsConstructor;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/v1/medicines")
@RequiredArgsConstructor
public class MedicineController {
    private final MedicineService service;

    @GetMapping
    public ResponseEntity<List<MedicineDTO>> getAll() {
        return ResponseEntity.ok(service.getAllMedicines());
    }

    @GetMapping("/{id}")
    public ResponseEntity<MedicineDTO> getById(@PathVariable String id) {
        return ResponseEntity.ok(service.getMedicineById(id));
    }

    @PostMapping
    public ResponseEntity<MedicineDTO> save(@RequestBody MedicineDTO dto) {
        return ResponseEntity.status(HttpStatus.CREATED).body(service.createMedicine(dto));
    }

    @PutMapping("/{id}")
    public ResponseEntity<MedicineDTO> update(@PathVariable String id,
            @RequestBody MedicineDTO dto) {
        return ResponseEntity.ok(service.updateMedicine(id, dto));
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> delete(@PathVariable String id) {
        service.deleteMedicine(id);
        return ResponseEntity.noContent().build();
    }

    @GetMapping("/fetch-python")
    public ResponseEntity<Map<String, Object>> fetchPython() {
        return ResponseEntity.ok(service.fetchPythonInventory());
    }
}

package com.pharma.api.services;

import com.pharma.api.dto.MedicineDTO;
import com.pharma.api.entities.Medicine;
import com.pharma.api.exceptions.ResourceNotFoundException;
import com.pharma.api.repositories.MedicineRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestClientException;
import org.springframework.web.client.RestTemplate;

import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.stream.Collectors;

@Service
@RequiredArgsConstructor
public class MedicineService {

    private final MedicineRepository repository;
    private final RestTemplate restTemplate = new RestTemplate();

    @Value("${PYTHON_SERVER_URL:http://localhost:8000}")
    private String pythonServerUrl;

    public List<MedicineDTO> getAllMedicines() {
        return repository.findAll().stream().map(this::convertToDTO).collect(Collectors.toList());
    }

    public MedicineDTO getMedicineById(String id) {
        Medicine medicine = repository.findById(id)
                .orElseThrow(() -> new ResourceNotFoundException("Medicamento no encontrado"));
        return convertToDTO(medicine);
    }

    public MedicineDTO createMedicine(MedicineDTO dto) {
        Medicine medicine = new Medicine(UUID.randomUUID().toString(), dto.getClave(),
                dto.getDescription(), dto.getLot(), dto.getQuantity());
        return convertToDTO(repository.save(medicine));
    }

    public MedicineDTO updateMedicine(String id, MedicineDTO dto) {
        Medicine updatedData = new Medicine(id, dto.getClave(), dto.getDescription(), dto.getLot(),
                dto.getQuantity());
        Medicine result = repository.update(id, updatedData);
        if (result == null) {
            throw new ResourceNotFoundException("Medicamento no encontrado");
        }
        return convertToDTO(result);
    }

    public void deleteMedicine(String id) {
        if (!repository.delete(id)) {
            throw new ResourceNotFoundException("Medicamento no encontrado");
        }
    }

    public Map<String, Object> fetchPythonInventory() {
        try {
            String url = pythonServerUrl + "/v1/inventory";
            Map<?, ?> response = restTemplate.getForObject(url, Map.class);
            return Map.of("origen", "Servidor Python (FastAPI)", "datos_recibidos", response);
        } catch (RestClientException e) {
            return Map.of("error", "Error conectando al servidor Python: " + e.getMessage());
        }
    }

    private MedicineDTO convertToDTO(Medicine medicine) {
        MedicineDTO dto = new MedicineDTO();
        dto.setId(medicine.getId());
        dto.setClave(medicine.getClave());
        dto.setDescription(medicine.getDescription());
        dto.setLot(medicine.getLot());
        dto.setQuantity(medicine.getQuantity());
        return dto;
    }
}

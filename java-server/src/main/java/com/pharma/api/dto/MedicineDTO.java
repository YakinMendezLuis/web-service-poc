package com.pharma.api.dto;

import lombok.Data;

@Data
public class MedicineDTO {
    private String id;
    private String clave;
    private String description;
    private String lot;
    private Integer quantity;
}

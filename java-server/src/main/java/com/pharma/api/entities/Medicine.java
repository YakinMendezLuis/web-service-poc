package com.pharma.api.entities;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@AllArgsConstructor
@NoArgsConstructor
public class Medicine {
    private String id;
    private String clave;
    private String description;
    private String lot;
    private Integer quantity;
}
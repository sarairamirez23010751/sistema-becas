package com.sistemabecas.backend.controller;

import com.sistemabecas.backend.dto.EstadisticasDTO;
import com.sistemabecas.backend.service.EstadisticaService;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class EstadisticaController {

    private final EstadisticaService estadisticaService;

    public EstadisticaController(EstadisticaService estadisticaService) {
        this.estadisticaService = estadisticaService;
    }

    @GetMapping("/api/estadisticas")
    public EstadisticasDTO resumen() {
        return estadisticaService.resumen();
    }
}

package com.sistemabecas.backend.controller;

import com.sistemabecas.backend.dto.EstudianteDTO;
import com.sistemabecas.backend.dto.PerfilEstudianteDTO;
import com.sistemabecas.backend.service.EstudianteService;
import jakarta.validation.Valid;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/estudiantes")
public class EstudianteController {

    private final EstudianteService estudianteService;

    public EstudianteController(EstudianteService estudianteService) {
        this.estudianteService = estudianteService;
    }

    @GetMapping
    public List<EstudianteDTO> listar() {
        return estudianteService.listar();
    }

    @GetMapping("/{id}")
    public EstudianteDTO buscar(@PathVariable Long id) {
        return estudianteService.buscar(id);
    }

    @PutMapping("/{id}")
    public EstudianteDTO actualizar(@PathVariable Long id, @Valid @RequestBody PerfilEstudianteDTO dto) {
        return estudianteService.actualizar(id, dto);
    }

    @GetMapping("/mi-perfil")
    public EstudianteDTO miPerfil(@AuthenticationPrincipal Jwt jwt) {
        return estudianteService.miPerfil(Long.valueOf(jwt.getSubject()));
    }

    @PutMapping("/mi-perfil")
    public EstudianteDTO actualizarMiPerfil(@AuthenticationPrincipal Jwt jwt, @Valid @RequestBody PerfilEstudianteDTO dto) {
        return estudianteService.actualizarMiPerfil(Long.valueOf(jwt.getSubject()), dto);
    }
}

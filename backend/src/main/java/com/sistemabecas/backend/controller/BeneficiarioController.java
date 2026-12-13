package com.sistemabecas.backend.controller;

import com.sistemabecas.backend.dto.BajaDTO;
import com.sistemabecas.backend.dto.BeneficiarioDTO;
import com.sistemabecas.backend.service.BeneficiarioService;
import jakarta.validation.Valid;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/beneficiarios")
public class BeneficiarioController {

    private final BeneficiarioService beneficiarioService;

    public BeneficiarioController(BeneficiarioService beneficiarioService) {
        this.beneficiarioService = beneficiarioService;
    }

    @GetMapping
    public List<BeneficiarioDTO> listar() {
        return beneficiarioService.listar();
    }

    @GetMapping("/mios")
    public List<BeneficiarioDTO> mios(@AuthenticationPrincipal Jwt jwt) {
        return beneficiarioService.mios(Long.valueOf(jwt.getSubject()));
    }

    @PutMapping("/{id}/baja")
    public BeneficiarioDTO baja(@PathVariable Long id, @Valid @RequestBody BajaDTO dto) {
        return beneficiarioService.darDeBaja(id, dto);
    }
}

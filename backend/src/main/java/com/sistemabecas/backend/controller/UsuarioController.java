package com.sistemabecas.backend.controller;

import com.sistemabecas.backend.dto.UsuarioRegistroDTO;
import com.sistemabecas.backend.dto.UsuarioRespuestaDTO;
import com.sistemabecas.backend.service.UsuarioService;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/** Administración de cuentas (solo ADMIN). El CORS se configura de forma global en SecurityConfig. */
@RestController
@RequestMapping("/api/usuarios")
public class UsuarioController {

    private final UsuarioService usuarioService;

    public UsuarioController(UsuarioService usuarioService) {
        this.usuarioService = usuarioService;
    }

    @GetMapping
    public List<UsuarioRespuestaDTO> listar() {
        return usuarioService.listar();
    }

    @GetMapping("/{id}")
    public UsuarioRespuestaDTO buscar(@PathVariable Long id) {
        return usuarioService.buscar(id);
    }

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    public UsuarioRespuestaDTO guardar(@Valid @RequestBody UsuarioRegistroDTO dto) {
        return usuarioService.guardar(dto);
    }

    @PutMapping("/{id}")
    public UsuarioRespuestaDTO actualizar(@PathVariable Long id, @Valid @RequestBody UsuarioRegistroDTO dto,
                                          @AuthenticationPrincipal Jwt jwt) {
        return usuarioService.actualizar(id, dto, Long.valueOf(jwt.getSubject()));
    }

    @DeleteMapping("/{id}")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void eliminar(@PathVariable Long id, @AuthenticationPrincipal Jwt jwt) {
        usuarioService.eliminar(id, Long.valueOf(jwt.getSubject()));
    }
}

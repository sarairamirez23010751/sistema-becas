package com.sistemabecas.backend.controller;

import com.sistemabecas.backend.dto.LoginDTO;
import com.sistemabecas.backend.dto.LoginRespuestaDTO;
import com.sistemabecas.backend.dto.RegistroEstudianteDTO;
import com.sistemabecas.backend.dto.UsuarioRespuestaDTO;
import com.sistemabecas.backend.service.AuthService;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/auth")
public class AuthController {

    private final AuthService authService;

    public AuthController(AuthService authService) {
        this.authService = authService;
    }

    @PostMapping("/login")
    public LoginRespuestaDTO login(@Valid @RequestBody LoginDTO dto) {
        return authService.login(dto);
    }

    @PostMapping("/registro")
    @ResponseStatus(HttpStatus.CREATED)
    public LoginRespuestaDTO registro(@Valid @RequestBody RegistroEstudianteDTO dto) {
        return authService.registrar(dto);
    }

    @GetMapping("/perfil")
    public UsuarioRespuestaDTO perfil(@AuthenticationPrincipal Jwt jwt) {
        return authService.perfil(Long.valueOf(jwt.getSubject()));
    }
}

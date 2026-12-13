package com.sistemabecas.backend.controller;

import com.sistemabecas.backend.dto.ResolucionDTO;
import com.sistemabecas.backend.dto.SolicitudDTO;
import com.sistemabecas.backend.dto.SolicitudRespuestaDTO;
import com.sistemabecas.backend.model.EstadoSolicitud;
import com.sistemabecas.backend.service.SolicitudService;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/solicitudes")
public class SolicitudController {

    private final SolicitudService solicitudService;

    public SolicitudController(SolicitudService solicitudService) {
        this.solicitudService = solicitudService;
    }

    /** ADMIN: todas las solicitudes, opcionalmente filtradas por estado. */
    @GetMapping
    public List<SolicitudRespuestaDTO> listar(@RequestParam(required = false) EstadoSolicitud estado) {
        return solicitudService.listar(estado);
    }

    @GetMapping("/{id}")
    public SolicitudRespuestaDTO buscar(@PathVariable Long id) {
        return solicitudService.buscar(id);
    }

    /** ESTUDIANTE: sus propias solicitudes. */
    @GetMapping("/mias")
    public List<SolicitudRespuestaDTO> mias(@AuthenticationPrincipal Jwt jwt) {
        return solicitudService.mias(Long.valueOf(jwt.getSubject()));
    }

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    public SolicitudRespuestaDTO crear(@AuthenticationPrincipal Jwt jwt, @Valid @RequestBody SolicitudDTO dto) {
        return solicitudService.crear(Long.valueOf(jwt.getSubject()), dto);
    }

    @PutMapping("/{id}/aprobar")
    public SolicitudRespuestaDTO aprobar(@PathVariable Long id, @Valid @RequestBody(required = false) ResolucionDTO dto) {
        return solicitudService.aprobar(id, dto);
    }

    @PutMapping("/{id}/rechazar")
    public SolicitudRespuestaDTO rechazar(@PathVariable Long id, @Valid @RequestBody(required = false) ResolucionDTO dto) {
        return solicitudService.rechazar(id, dto);
    }

    @PutMapping("/{id}/cancelar")
    public SolicitudRespuestaDTO cancelar(@PathVariable Long id, @AuthenticationPrincipal Jwt jwt) {
        return solicitudService.cancelar(id, Long.valueOf(jwt.getSubject()));
    }
}

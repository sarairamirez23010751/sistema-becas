package com.sistemabecas.backend.controller;

import com.sistemabecas.backend.dto.ConvocatoriaDTO;
import com.sistemabecas.backend.dto.ConvocatoriaRespuestaDTO;
import com.sistemabecas.backend.service.ConvocatoriaService;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/convocatorias")
public class ConvocatoriaController {

    private final ConvocatoriaService convocatoriaService;

    public ConvocatoriaController(ConvocatoriaService convocatoriaService) {
        this.convocatoriaService = convocatoriaService;
    }

    @GetMapping
    public List<ConvocatoriaRespuestaDTO> listar(@RequestParam(defaultValue = "false") boolean abiertas) {
        return convocatoriaService.listar(abiertas);
    }

    @GetMapping("/{id}")
    public ConvocatoriaRespuestaDTO buscar(@PathVariable Long id) {
        return convocatoriaService.buscar(id);
    }

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    public ConvocatoriaRespuestaDTO crear(@Valid @RequestBody ConvocatoriaDTO dto) {
        return convocatoriaService.crear(dto);
    }

    @PutMapping("/{id}")
    public ConvocatoriaRespuestaDTO actualizar(@PathVariable Long id, @Valid @RequestBody ConvocatoriaDTO dto) {
        return convocatoriaService.actualizar(id, dto);
    }

    @DeleteMapping("/{id}")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void eliminar(@PathVariable Long id) {
        convocatoriaService.eliminar(id);
    }
}

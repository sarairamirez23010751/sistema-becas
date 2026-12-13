package com.sistemabecas.backend.controller;

import com.sistemabecas.backend.dto.MensajeContactoDTO;
import com.sistemabecas.backend.dto.MensajeContactoRespuestaDTO;
import com.sistemabecas.backend.service.ContactoService;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/contacto")
public class ContactoController {

    private final ContactoService contactoService;

    public ContactoController(ContactoService contactoService) {
        this.contactoService = contactoService;
    }

    /** Público: dudas, quejas y solicitudes de derechos ARCO. */
    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    public Map<String, Object> enviar(@Valid @RequestBody MensajeContactoDTO dto) {
        var m = contactoService.enviar(dto);
        return Map.of("idMensaje", m.idMensaje(),
                "mensaje", "Recibimos tu mensaje. Te responderemos al correo indicado en un plazo máximo de 5 días hábiles.");
    }

    @GetMapping
    public List<MensajeContactoRespuestaDTO> listar() {
        return contactoService.listar();
    }

    @PutMapping("/{id}/atendido")
    public MensajeContactoRespuestaDTO atendido(@PathVariable Long id) {
        return contactoService.marcarAtendido(id);
    }
}

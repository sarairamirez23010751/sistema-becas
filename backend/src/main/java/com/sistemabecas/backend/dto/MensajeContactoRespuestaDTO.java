package com.sistemabecas.backend.dto;

import com.sistemabecas.backend.model.MensajeContacto;
import com.sistemabecas.backend.model.TipoMensaje;

import java.time.LocalDateTime;

public record MensajeContactoRespuestaDTO(
        Long idMensaje, String nombre, String correo, TipoMensaje tipo,
        String asunto, String mensaje, boolean atendido, LocalDateTime fechaEnvio
) {
    public static MensajeContactoRespuestaDTO de(MensajeContacto m) {
        return new MensajeContactoRespuestaDTO(m.getIdMensaje(), m.getNombre(), m.getCorreo(), m.getTipo(),
                m.getAsunto(), m.getMensaje(), m.isAtendido(), m.getFechaEnvio());
    }
}

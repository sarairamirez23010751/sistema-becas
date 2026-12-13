package com.sistemabecas.backend.dto;

import jakarta.validation.constraints.Size;

/** Observaciones al aprobar o rechazar una solicitud (al rechazar son obligatorias). */
public record ResolucionDTO(
        @Size(max = 500, message = "Las observaciones no pueden rebasar 500 caracteres")
        String observaciones
) {
}

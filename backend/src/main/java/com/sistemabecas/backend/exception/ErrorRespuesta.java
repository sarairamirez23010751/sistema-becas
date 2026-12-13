package com.sistemabecas.backend.exception;

import java.time.LocalDateTime;
import java.util.Map;

/** Formato único de error de la API: mensaje claro, sin detalles internos (sin trazas ni SQL). */
public record ErrorRespuesta(
        LocalDateTime fecha,
        int estado,
        String error,
        String mensaje,
        String ruta,
        Map<String, String> campos
) {
}

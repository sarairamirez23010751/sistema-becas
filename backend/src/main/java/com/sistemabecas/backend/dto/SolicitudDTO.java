package com.sistemabecas.backend.dto;

import jakarta.validation.constraints.*;

import java.math.BigDecimal;

/** Solicitud de beca que envía un estudiante. */
public record SolicitudDTO(
        @NotNull(message = "La convocatoria es obligatoria")
        Long idConvocatoria,

        @NotBlank(message = "El motivo es obligatorio")
        @Size(min = 20, max = 1500, message = "El motivo debe tener entre 20 y 1500 caracteres")
        String motivo,

        @NotNull(message = "El ingreso familiar mensual es obligatorio")
        @DecimalMin(value = "0.0", message = "El ingreso no puede ser negativo")
        @Digits(integer = 8, fraction = 2, message = "El ingreso tiene un formato no válido")
        BigDecimal ingresoFamiliarMensual,

        @NotNull(message = "El número de dependientes es obligatorio")
        @Min(value = 0, message = "Los dependientes no pueden ser negativos")
        @Max(value = 20, message = "El máximo de dependientes es 20")
        Integer dependientes
) {
}

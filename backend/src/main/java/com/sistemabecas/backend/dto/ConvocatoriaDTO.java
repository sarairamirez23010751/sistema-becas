package com.sistemabecas.backend.dto;

import com.sistemabecas.backend.model.EstadoConvocatoria;
import com.sistemabecas.backend.model.TipoApoyo;
import jakarta.validation.constraints.*;

import java.math.BigDecimal;
import java.time.LocalDate;

/** Entrada para crear o editar una convocatoria. */
public record ConvocatoriaDTO(
        @NotBlank(message = "El título es obligatorio")
        @Size(min = 5, max = 150, message = "El título debe tener entre 5 y 150 caracteres")
        String titulo,

        @NotBlank(message = "La descripción es obligatoria")
        @Size(min = 20, max = 2000, message = "La descripción debe tener entre 20 y 2000 caracteres")
        String descripcion,

        @NotNull(message = "El tipo de apoyo es obligatorio")
        TipoApoyo tipoApoyo,

        @NotNull(message = "La fecha de inicio es obligatoria")
        LocalDate fechaInicio,

        @NotNull(message = "La fecha de cierre es obligatoria")
        LocalDate fechaFin,

        @NotNull(message = "El cupo es obligatorio")
        @Min(value = 1, message = "El cupo debe ser mayor que cero")
        @Max(value = 10000, message = "El cupo máximo es 10000")
        Integer cupo,

        @NotNull(message = "El promedio mínimo es obligatorio")
        @DecimalMin(value = "0.0", message = "El promedio mínimo no puede ser negativo")
        @DecimalMax(value = "100.0", message = "El promedio mínimo no puede pasar de 100")
        BigDecimal promedioMinimo,

        EstadoConvocatoria estado
) {
}

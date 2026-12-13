package com.sistemabecas.backend.dto;

import jakarta.validation.constraints.*;

import java.math.BigDecimal;

/** Datos que el estudiante puede actualizar de su perfil (o el administrador en su nombre). */
public record PerfilEstudianteDTO(
        @NotBlank(message = "El nombre es obligatorio")
        @Size(min = 3, max = 120, message = "El nombre debe tener entre 3 y 120 caracteres")
        String nombre,

        @NotBlank(message = "La carrera es obligatoria")
        @Size(max = 100, message = "La carrera no puede rebasar 100 caracteres")
        String carrera,

        @NotNull(message = "El semestre es obligatorio")
        @Min(value = 1, message = "El semestre mínimo es 1")
        @Max(value = 14, message = "El semestre máximo es 14")
        Integer semestre,

        @NotNull(message = "El promedio es obligatorio")
        @DecimalMin(value = "0.0", message = "El promedio no puede ser negativo")
        @DecimalMax(value = "100.0", message = "El promedio máximo es 100")
        BigDecimal promedio,

        @Pattern(regexp = "^$|^\\d{10}$", message = "El teléfono debe tener 10 dígitos")
        String telefono
) {
}

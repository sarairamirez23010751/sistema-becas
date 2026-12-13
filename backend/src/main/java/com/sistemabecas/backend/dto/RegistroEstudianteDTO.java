package com.sistemabecas.backend.dto;

import jakarta.validation.constraints.*;

import java.math.BigDecimal;

/** Registro público de un estudiante (crea su usuario y su perfil). */
public record RegistroEstudianteDTO(
        @NotBlank(message = "El nombre es obligatorio")
        @Size(min = 3, max = 120, message = "El nombre debe tener entre 3 y 120 caracteres")
        String nombre,

        @NotBlank(message = "El correo es obligatorio")
        @Email(message = "El correo no tiene un formato válido")
        @Size(max = 150, message = "El correo no puede rebasar 150 caracteres")
        String correo,

        @NotBlank(message = "La contraseña es obligatoria")
        @Pattern(regexp = "^(?=.*[A-Za-z])(?=.*\\d).{8,72}$",
                message = "La contraseña debe tener de 8 a 72 caracteres, con al menos una letra y un número")
        String contrasena,

        @NotBlank(message = "El número de control es obligatorio")
        @Pattern(regexp = "^\\d{8}$", message = "El número de control debe tener 8 dígitos")
        String numeroControl,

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
        String telefono,

        @AssertTrue(message = "Debes aceptar el aviso de privacidad para registrarte")
        boolean aceptaPrivacidad
) {
}

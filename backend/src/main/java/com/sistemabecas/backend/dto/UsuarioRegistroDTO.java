package com.sistemabecas.backend.dto;

import com.sistemabecas.backend.model.Rol;
import jakarta.validation.constraints.*;

/** Alta o edición de un usuario por el administrador. En edición la contraseña es opcional. */
public record UsuarioRegistroDTO(
        @NotBlank(message = "El nombre es obligatorio")
        @Size(min = 3, max = 120, message = "El nombre debe tener entre 3 y 120 caracteres")
        String nombre,

        @NotBlank(message = "El correo es obligatorio")
        @Email(message = "El correo no tiene un formato válido")
        @Size(max = 150, message = "El correo no puede rebasar 150 caracteres")
        String correo,

        @Pattern(regexp = "^$|^(?=.*[A-Za-z])(?=.*\\d).{8,72}$",
                message = "La contraseña debe tener de 8 a 72 caracteres, con al menos una letra y un número")
        String contrasena,

        @NotNull(message = "El rol es obligatorio")
        Rol rol,

        Boolean activo
) {
}

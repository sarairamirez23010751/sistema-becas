package com.sistemabecas.backend.dto;

import com.sistemabecas.backend.model.TipoMensaje;
import jakarta.validation.constraints.*;

public record MensajeContactoDTO(
        @NotBlank(message = "El nombre es obligatorio")
        @Size(max = 120, message = "El nombre no puede rebasar 120 caracteres")
        String nombre,

        @NotBlank(message = "El correo es obligatorio")
        @Email(message = "El correo no tiene un formato válido")
        String correo,

        @NotNull(message = "El tipo de mensaje es obligatorio")
        TipoMensaje tipo,

        @NotBlank(message = "El asunto es obligatorio")
        @Size(min = 5, max = 150, message = "El asunto debe tener entre 5 y 150 caracteres")
        String asunto,

        @NotBlank(message = "El mensaje es obligatorio")
        @Size(min = 10, max = 2000, message = "El mensaje debe tener entre 10 y 2000 caracteres")
        String mensaje
) {
}

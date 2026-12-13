package com.sistemabecas.backend.dto;

import com.sistemabecas.backend.model.Rol;
import com.sistemabecas.backend.model.Usuario;

import java.time.LocalDateTime;

/** Lo que la API devuelve de un usuario: nunca incluye la contraseña. */
public record UsuarioRespuestaDTO(
        Long idUsuario,
        String nombre,
        String correo,
        Rol rol,
        boolean activo,
        LocalDateTime fechaRegistro
) {
    public static UsuarioRespuestaDTO de(Usuario u) {
        return new UsuarioRespuestaDTO(u.getIdUsuario(), u.getNombre(), u.getCorreo(),
                u.getRol(), u.isActivo(), u.getFechaRegistro());
    }
}

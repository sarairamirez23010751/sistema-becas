package com.sistemabecas.backend.dto;

public record LoginRespuestaDTO(String token, long expiraEnSegundos, UsuarioRespuestaDTO usuario) {
}

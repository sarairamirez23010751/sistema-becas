package com.sistemabecas.backend.config;

import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.security.core.AuthenticationException;
import org.springframework.security.web.AuthenticationEntryPoint;
import org.springframework.security.web.access.AccessDeniedHandler;
import org.springframework.stereotype.Component;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.time.LocalDateTime;

/** Responde 401 / 403 con el mismo formato JSON que el resto de los errores de la API. */
@Component
public class ManejadorErroresSeguridad implements AuthenticationEntryPoint, AccessDeniedHandler {

    private void escribir(HttpServletRequest req, HttpServletResponse res, int estado, String error, String mensaje)
            throws IOException {
        res.setStatus(estado);
        res.setContentType("application/json");
        res.setCharacterEncoding(StandardCharsets.UTF_8.name());
        res.getWriter().write("""
                {"fecha":"%s","estado":%d,"error":"%s","mensaje":"%s","ruta":"%s","campos":null}"""
                .formatted(LocalDateTime.now(), estado, error, mensaje, req.getRequestURI().replace("\"", "")));
    }

    @Override
    public void commence(HttpServletRequest req, HttpServletResponse res, AuthenticationException ex) throws IOException {
        escribir(req, res, 401, "Unauthorized", "Inicia sesión para continuar (token ausente, inválido o vencido).");
    }

    @Override
    public void handle(HttpServletRequest req, HttpServletResponse res, AccessDeniedException ex) throws IOException {
        escribir(req, res, 403, "Forbidden", "No tienes permiso para realizar esta acción.");
    }
}

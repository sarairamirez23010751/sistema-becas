package com.sistemabecas.backend.config;

import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.core.Ordered;
import org.springframework.core.annotation.Order;
import org.springframework.stereotype.Component;
import org.springframework.web.filter.OncePerRequestFilter;

import java.io.IOException;

/**
 * Agrega el encabezado X-Instancia a todas las respuestas para saber qué instancia de
 * Spring Boot atendió cada solicitud cuando hay un balanceador (Nginx) enfrente.
 */
@Component
@Order(Ordered.HIGHEST_PRECEDENCE)
public class InstanciaFilter extends OncePerRequestFilter {

    @Value("${app.instancia}")
    private String instancia;

    @Override
    protected void doFilterInternal(HttpServletRequest req, HttpServletResponse res, FilterChain chain)
            throws ServletException, IOException {
        res.setHeader("X-Instancia", instancia);
        chain.doFilter(req, res);
    }
}

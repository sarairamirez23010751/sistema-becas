package com.sistemabecas.backend.controller;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

import java.net.InetAddress;
import java.time.LocalDateTime;
import java.util.LinkedHashMap;
import java.util.Map;

@RestController
public class InicioController {

    @Value("${app.instancia}")
    private String instancia;

    @GetMapping("/")
    public String inicio() {
        return "Bienvenido al Sistema de Becas Alimenticias";
    }

    /** Estado del servicio e instancia que respondió (lo usan Nginx, k6 y el proveedor de nube). */
    @GetMapping("/api/salud")
    public Map<String, Object> salud() throws Exception {
        Map<String, Object> r = new LinkedHashMap<>();
        r.put("estado", "OK");
        r.put("instancia", instancia);
        r.put("host", InetAddress.getLocalHost().getHostName());
        r.put("fecha", LocalDateTime.now());
        return r;
    }
}

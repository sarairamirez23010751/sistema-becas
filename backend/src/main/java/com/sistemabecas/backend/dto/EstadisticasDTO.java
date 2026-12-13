package com.sistemabecas.backend.dto;

import java.util.List;

public record EstadisticasDTO(
        long estudiantes,
        long convocatoriasAbiertas,
        long solicitudesPendientes,
        long solicitudesAprobadas,
        long solicitudesRechazadas,
        long beneficiariosActivos,
        long mensajesSinAtender,
        List<Ocupacion> ocupacion
) {
    public record Ocupacion(Long idConvocatoria, String titulo, int cupo, long beneficiarios) {
    }
}

package com.sistemabecas.backend.dto;

import com.sistemabecas.backend.model.EstadoSolicitud;
import com.sistemabecas.backend.model.Solicitud;

import java.math.BigDecimal;
import java.time.LocalDateTime;

public record SolicitudRespuestaDTO(
        Long idSolicitud,
        Long idEstudiante,
        String nombreEstudiante,
        String numeroControl,
        BigDecimal promedio,
        Long idConvocatoria,
        String tituloConvocatoria,
        String motivo,
        BigDecimal ingresoFamiliarMensual,
        Integer dependientes,
        EstadoSolicitud estado,
        String observaciones,
        LocalDateTime fechaSolicitud,
        LocalDateTime fechaResolucion
) {
    public static SolicitudRespuestaDTO de(Solicitud s) {
        var e = s.getEstudiante();
        var c = s.getConvocatoria();
        return new SolicitudRespuestaDTO(s.getIdSolicitud(), e.getIdEstudiante(), e.getUsuario().getNombre(),
                e.getNumeroControl(), e.getPromedio(), c.getIdConvocatoria(), c.getTitulo(), s.getMotivo(),
                s.getIngresoFamiliarMensual(), s.getDependientes(), s.getEstado(), s.getObservaciones(),
                s.getFechaSolicitud(), s.getFechaResolucion());
    }
}

package com.sistemabecas.backend.dto;

import com.sistemabecas.backend.model.Convocatoria;
import com.sistemabecas.backend.model.EstadoConvocatoria;
import com.sistemabecas.backend.model.TipoApoyo;

import java.math.BigDecimal;
import java.time.LocalDate;

public record ConvocatoriaRespuestaDTO(
        Long idConvocatoria,
        String titulo,
        String descripcion,
        TipoApoyo tipoApoyo,
        LocalDate fechaInicio,
        LocalDate fechaFin,
        Integer cupo,
        BigDecimal promedioMinimo,
        EstadoConvocatoria estado,
        boolean aceptaSolicitudes
) {
    public static ConvocatoriaRespuestaDTO de(Convocatoria c) {
        return new ConvocatoriaRespuestaDTO(c.getIdConvocatoria(), c.getTitulo(), c.getDescripcion(),
                c.getTipoApoyo(), c.getFechaInicio(), c.getFechaFin(), c.getCupo(), c.getPromedioMinimo(),
                c.getEstado(), c.aceptaSolicitudes(LocalDate.now()));
    }
}

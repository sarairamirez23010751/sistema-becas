package com.sistemabecas.backend.dto;

import com.sistemabecas.backend.model.Beneficiario;
import com.sistemabecas.backend.model.EstadoBeneficiario;
import com.sistemabecas.backend.model.TipoApoyo;

import java.time.LocalDate;

public record BeneficiarioDTO(
        Long idBeneficiario,
        Long idSolicitud,
        String nombreEstudiante,
        String numeroControl,
        String carrera,
        String tituloConvocatoria,
        TipoApoyo tipoApoyo,
        LocalDate fechaAlta,
        LocalDate fechaFinVigencia,
        EstadoBeneficiario estado,
        String motivoBaja
) {
    public static BeneficiarioDTO de(Beneficiario b) {
        var s = b.getSolicitud();
        var e = s.getEstudiante();
        return new BeneficiarioDTO(b.getIdBeneficiario(), s.getIdSolicitud(), e.getUsuario().getNombre(),
                e.getNumeroControl(), e.getCarrera(), s.getConvocatoria().getTitulo(),
                s.getConvocatoria().getTipoApoyo(), b.getFechaAlta(), b.getFechaFinVigencia(),
                b.getEstado(), b.getMotivoBaja());
    }
}

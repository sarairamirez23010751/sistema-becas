package com.sistemabecas.backend.dto;

import com.sistemabecas.backend.model.Estudiante;

import java.math.BigDecimal;

public record EstudianteDTO(
        Long idEstudiante,
        Long idUsuario,
        String nombre,
        String correo,
        String numeroControl,
        String carrera,
        Integer semestre,
        BigDecimal promedio,
        String telefono,
        boolean activo
) {
    public static EstudianteDTO de(Estudiante e) {
        return new EstudianteDTO(e.getIdEstudiante(), e.getUsuario().getIdUsuario(), e.getUsuario().getNombre(),
                e.getUsuario().getCorreo(), e.getNumeroControl(), e.getCarrera(), e.getSemestre(),
                e.getPromedio(), e.getTelefono(), e.getUsuario().isActivo());
    }
}

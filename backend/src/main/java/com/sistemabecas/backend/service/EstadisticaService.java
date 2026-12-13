package com.sistemabecas.backend.service;

import com.sistemabecas.backend.dto.EstadisticasDTO;
import com.sistemabecas.backend.model.EstadoBeneficiario;
import com.sistemabecas.backend.model.EstadoConvocatoria;
import com.sistemabecas.backend.model.EstadoSolicitud;
import com.sistemabecas.backend.repository.*;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class EstadisticaService {

    private final EstudianteRepository estudianteRepository;
    private final ConvocatoriaRepository convocatoriaRepository;
    private final SolicitudRepository solicitudRepository;
    private final BeneficiarioRepository beneficiarioRepository;
    private final MensajeContactoRepository mensajeRepository;

    public EstadisticaService(EstudianteRepository estudianteRepository, ConvocatoriaRepository convocatoriaRepository,
                              SolicitudRepository solicitudRepository, BeneficiarioRepository beneficiarioRepository,
                              MensajeContactoRepository mensajeRepository) {
        this.estudianteRepository = estudianteRepository;
        this.convocatoriaRepository = convocatoriaRepository;
        this.solicitudRepository = solicitudRepository;
        this.beneficiarioRepository = beneficiarioRepository;
        this.mensajeRepository = mensajeRepository;
    }

    @Transactional(readOnly = true)
    public EstadisticasDTO resumen() {
        var ocupacion = beneficiarioRepository.ocupacionPorConvocatoria().stream()
                .map(f -> new EstadisticasDTO.Ocupacion((Long) f[0], (String) f[1], (Integer) f[2], (Long) f[3]))
                .toList();
        return new EstadisticasDTO(
                estudianteRepository.count(),
                convocatoriaRepository.countByEstado(EstadoConvocatoria.ABIERTA),
                solicitudRepository.countByEstado(EstadoSolicitud.PENDIENTE),
                solicitudRepository.countByEstado(EstadoSolicitud.APROBADA),
                solicitudRepository.countByEstado(EstadoSolicitud.RECHAZADA),
                beneficiarioRepository.countByEstado(EstadoBeneficiario.ACTIVO),
                mensajeRepository.countByAtendidoFalse(),
                ocupacion);
    }
}

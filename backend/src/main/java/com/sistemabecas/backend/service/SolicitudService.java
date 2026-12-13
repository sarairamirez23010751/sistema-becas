package com.sistemabecas.backend.service;

import com.sistemabecas.backend.dto.ResolucionDTO;
import com.sistemabecas.backend.dto.SolicitudDTO;
import com.sistemabecas.backend.dto.SolicitudRespuestaDTO;
import com.sistemabecas.backend.exception.RecursoNoEncontradoException;
import com.sistemabecas.backend.exception.ReglaNegocioException;
import com.sistemabecas.backend.model.*;
import com.sistemabecas.backend.repository.BeneficiarioRepository;
import com.sistemabecas.backend.repository.ConvocatoriaRepository;
import com.sistemabecas.backend.repository.SolicitudRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.List;

@Service
public class SolicitudService {

    /** Vigencia del apoyo a partir de la aprobación (regla de negocio RN-07). */
    static final int MESES_VIGENCIA = 6;

    private final SolicitudRepository solicitudRepository;
    private final ConvocatoriaRepository convocatoriaRepository;
    private final BeneficiarioRepository beneficiarioRepository;
    private final EstudianteService estudianteService;
    private final ConvocatoriaService convocatoriaService;

    public SolicitudService(SolicitudRepository solicitudRepository, ConvocatoriaRepository convocatoriaRepository,
                            BeneficiarioRepository beneficiarioRepository, EstudianteService estudianteService,
                            ConvocatoriaService convocatoriaService) {
        this.solicitudRepository = solicitudRepository;
        this.convocatoriaRepository = convocatoriaRepository;
        this.beneficiarioRepository = beneficiarioRepository;
        this.estudianteService = estudianteService;
        this.convocatoriaService = convocatoriaService;
    }

    @Transactional(readOnly = true)
    public List<SolicitudRespuestaDTO> listar(EstadoSolicitud estado) {
        return solicitudRepository.listarConDetalle(estado).stream().map(SolicitudRespuestaDTO::de).toList();
    }

    @Transactional(readOnly = true)
    public SolicitudRespuestaDTO buscar(Long id) {
        return SolicitudRespuestaDTO.de(obtener(id));
    }

    @Transactional(readOnly = true)
    public List<SolicitudRespuestaDTO> mias(Long idUsuario) {
        var e = estudianteService.obtenerPorUsuario(idUsuario);
        return solicitudRepository.listarDeEstudiante(e.getIdEstudiante()).stream().map(SolicitudRespuestaDTO::de).toList();
    }

    private Solicitud obtener(Long id) {
        return solicitudRepository.buscarConDetalle(id)
                .orElseThrow(() -> new RecursoNoEncontradoException("No existe la solicitud con id " + id));
    }

    /** RN-01 a RN-04: convocatoria abierta y vigente, promedio mínimo y una solicitud por convocatoria. */
    @Transactional
    public SolicitudRespuestaDTO crear(Long idUsuario, SolicitudDTO dto) {
        var estudiante = estudianteService.obtenerPorUsuario(idUsuario);
        var convocatoria = convocatoriaService.obtener(dto.idConvocatoria());
        if (!convocatoria.aceptaSolicitudes(LocalDate.now())) {
            throw new ReglaNegocioException("La convocatoria no está abierta o está fuera de su periodo de registro");
        }
        if (estudiante.getPromedio().compareTo(convocatoria.getPromedioMinimo()) < 0) {
            throw new ReglaNegocioException("Tu promedio (" + estudiante.getPromedio()
                    + ") es menor que el mínimo de la convocatoria (" + convocatoria.getPromedioMinimo() + ")");
        }
        if (solicitudRepository.existsByEstudianteIdEstudianteAndConvocatoriaIdConvocatoria(
                estudiante.getIdEstudiante(), convocatoria.getIdConvocatoria())) {
            throw new ReglaNegocioException("Ya enviaste una solicitud para esta convocatoria");
        }
        var s = new Solicitud();
        s.setEstudiante(estudiante);
        s.setConvocatoria(convocatoria);
        s.setMotivo(dto.motivo().trim());
        s.setIngresoFamiliarMensual(dto.ingresoFamiliarMensual());
        s.setDependientes(dto.dependientes());
        s.setEstado(EstadoSolicitud.PENDIENTE);
        return SolicitudRespuestaDTO.de(solicitudRepository.save(s));
    }

    /** RN-05 y RN-06: solo se aprueban pendientes y sin rebasar el cupo. Crea el beneficiario. */
    @Transactional
    public SolicitudRespuestaDTO aprobar(Long id, ResolucionDTO dto) {
        var s = obtener(id);
        exigirPendiente(s);
        // Bloqueo de la fila de la convocatoria: serializa aprobaciones concurrentes (aun entre instancias)
        var convocatoria = convocatoriaRepository.bloquearPorId(s.getConvocatoria().getIdConvocatoria()).orElseThrow();
        long activos = beneficiarioRepository.contarPorConvocatoria(convocatoria.getIdConvocatoria(), EstadoBeneficiario.ACTIVO);
        if (activos >= convocatoria.getCupo()) {
            throw new ReglaNegocioException("La convocatoria ya no tiene cupo (" + convocatoria.getCupo() + " lugares ocupados)");
        }
        s.setEstado(EstadoSolicitud.APROBADA);
        s.setObservaciones(dto == null || dto.observaciones() == null ? null : dto.observaciones().trim());
        s.setFechaResolucion(LocalDateTime.now());

        var b = new Beneficiario();
        b.setSolicitud(s);
        b.setFechaAlta(LocalDate.now());
        b.setFechaFinVigencia(LocalDate.now().plusMonths(MESES_VIGENCIA));
        b.setEstado(EstadoBeneficiario.ACTIVO);
        beneficiarioRepository.save(b);
        return SolicitudRespuestaDTO.de(s);
    }

    @Transactional
    public SolicitudRespuestaDTO rechazar(Long id, ResolucionDTO dto) {
        var s = obtener(id);
        exigirPendiente(s);
        if (dto == null || dto.observaciones() == null || dto.observaciones().trim().length() < 10) {
            throw new ReglaNegocioException("Para rechazar una solicitud escribe el motivo (al menos 10 caracteres)");
        }
        s.setEstado(EstadoSolicitud.RECHAZADA);
        s.setObservaciones(dto.observaciones().trim());
        s.setFechaResolucion(LocalDateTime.now());
        return SolicitudRespuestaDTO.de(s);
    }

    /** El estudiante solo puede cancelar sus propias solicitudes pendientes. */
    @Transactional
    public SolicitudRespuestaDTO cancelar(Long id, Long idUsuario) {
        var s = obtener(id);
        if (!s.getEstudiante().getUsuario().getIdUsuario().equals(idUsuario)) {
            throw new RecursoNoEncontradoException("No existe la solicitud con id " + id);
        }
        exigirPendiente(s);
        s.setEstado(EstadoSolicitud.CANCELADA);
        s.setFechaResolucion(LocalDateTime.now());
        return SolicitudRespuestaDTO.de(s);
    }

    private void exigirPendiente(Solicitud s) {
        if (s.getEstado() != EstadoSolicitud.PENDIENTE) {
            throw new ReglaNegocioException("La solicitud ya fue resuelta (estado: " + s.getEstado() + ")");
        }
    }
}

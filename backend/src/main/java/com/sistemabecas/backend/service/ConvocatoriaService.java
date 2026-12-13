package com.sistemabecas.backend.service;

import com.sistemabecas.backend.dto.ConvocatoriaDTO;
import com.sistemabecas.backend.dto.ConvocatoriaRespuestaDTO;
import com.sistemabecas.backend.exception.RecursoNoEncontradoException;
import com.sistemabecas.backend.exception.ReglaNegocioException;
import com.sistemabecas.backend.model.Convocatoria;
import com.sistemabecas.backend.model.EstadoBeneficiario;
import com.sistemabecas.backend.model.EstadoConvocatoria;
import com.sistemabecas.backend.repository.BeneficiarioRepository;
import com.sistemabecas.backend.repository.ConvocatoriaRepository;
import com.sistemabecas.backend.repository.SolicitudRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
public class ConvocatoriaService {

    private final ConvocatoriaRepository convocatoriaRepository;
    private final SolicitudRepository solicitudRepository;
    private final BeneficiarioRepository beneficiarioRepository;

    public ConvocatoriaService(ConvocatoriaRepository convocatoriaRepository, SolicitudRepository solicitudRepository,
                               BeneficiarioRepository beneficiarioRepository) {
        this.convocatoriaRepository = convocatoriaRepository;
        this.solicitudRepository = solicitudRepository;
        this.beneficiarioRepository = beneficiarioRepository;
    }

    @Transactional(readOnly = true)
    public List<ConvocatoriaRespuestaDTO> listar(boolean soloAbiertas) {
        var lista = soloAbiertas
                ? convocatoriaRepository.findByEstadoOrderByFechaFinAsc(EstadoConvocatoria.ABIERTA)
                : convocatoriaRepository.findAllByOrderByFechaInicioDesc();
        return lista.stream().map(ConvocatoriaRespuestaDTO::de).toList();
    }

    @Transactional(readOnly = true)
    public ConvocatoriaRespuestaDTO buscar(Long id) {
        return ConvocatoriaRespuestaDTO.de(obtener(id));
    }

    Convocatoria obtener(Long id) {
        return convocatoriaRepository.findById(id)
                .orElseThrow(() -> new RecursoNoEncontradoException("No existe la convocatoria con id " + id));
    }

    @Transactional
    public ConvocatoriaRespuestaDTO crear(ConvocatoriaDTO dto) {
        validarFechas(dto);
        var c = new Convocatoria();
        aplicar(c, dto);
        return ConvocatoriaRespuestaDTO.de(convocatoriaRepository.save(c));
    }

    @Transactional
    public ConvocatoriaRespuestaDTO actualizar(Long id, ConvocatoriaDTO dto) {
        validarFechas(dto);
        var c = obtener(id);
        long activos = beneficiarioRepository.contarPorConvocatoria(id, EstadoBeneficiario.ACTIVO);
        if (dto.cupo() < activos) {
            throw new ReglaNegocioException("El cupo no puede ser menor que los " + activos + " beneficiarios activos");
        }
        aplicar(c, dto);
        return ConvocatoriaRespuestaDTO.de(c);
    }

    @Transactional
    public void eliminar(Long id) {
        var c = obtener(id);
        if (solicitudRepository.existsByConvocatoriaIdConvocatoria(id)) {
            throw new ReglaNegocioException("La convocatoria ya tiene solicitudes; ciérrala en lugar de eliminarla");
        }
        convocatoriaRepository.delete(c);
    }

    private void validarFechas(ConvocatoriaDTO dto) {
        if (dto.fechaFin().isBefore(dto.fechaInicio())) {
            throw new ReglaNegocioException("La fecha de cierre no puede ser anterior a la fecha de inicio");
        }
    }

    private void aplicar(Convocatoria c, ConvocatoriaDTO dto) {
        c.setTitulo(dto.titulo().trim());
        c.setDescripcion(dto.descripcion().trim());
        c.setTipoApoyo(dto.tipoApoyo());
        c.setFechaInicio(dto.fechaInicio());
        c.setFechaFin(dto.fechaFin());
        c.setCupo(dto.cupo());
        c.setPromedioMinimo(dto.promedioMinimo());
        c.setEstado(dto.estado() == null ? EstadoConvocatoria.ABIERTA : dto.estado());
    }
}

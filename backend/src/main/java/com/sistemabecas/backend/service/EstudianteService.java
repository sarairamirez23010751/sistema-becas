package com.sistemabecas.backend.service;

import com.sistemabecas.backend.dto.EstudianteDTO;
import com.sistemabecas.backend.dto.PerfilEstudianteDTO;
import com.sistemabecas.backend.exception.RecursoNoEncontradoException;
import com.sistemabecas.backend.model.Estudiante;
import com.sistemabecas.backend.repository.EstudianteRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
public class EstudianteService {

    private final EstudianteRepository estudianteRepository;

    public EstudianteService(EstudianteRepository estudianteRepository) {
        this.estudianteRepository = estudianteRepository;
    }

    @Transactional(readOnly = true)
    public List<EstudianteDTO> listar() {
        return estudianteRepository.listarConUsuario().stream().map(EstudianteDTO::de).toList();
    }

    @Transactional(readOnly = true)
    public EstudianteDTO buscar(Long id) {
        return EstudianteDTO.de(obtener(id));
    }

    @Transactional(readOnly = true)
    public EstudianteDTO miPerfil(Long idUsuario) {
        return EstudianteDTO.de(obtenerPorUsuario(idUsuario));
    }

    @Transactional
    public EstudianteDTO actualizar(Long id, PerfilEstudianteDTO dto) {
        return aplicar(obtener(id), dto);
    }

    @Transactional
    public EstudianteDTO actualizarMiPerfil(Long idUsuario, PerfilEstudianteDTO dto) {
        return aplicar(obtenerPorUsuario(idUsuario), dto);
    }

    private EstudianteDTO aplicar(Estudiante e, PerfilEstudianteDTO dto) {
        e.getUsuario().setNombre(dto.nombre().trim());
        e.setCarrera(dto.carrera().trim());
        e.setSemestre(dto.semestre());
        e.setPromedio(dto.promedio());
        e.setTelefono(dto.telefono() == null || dto.telefono().isBlank() ? null : dto.telefono());
        return EstudianteDTO.de(e);
    }

    Estudiante obtener(Long id) {
        return estudianteRepository.findById(id)
                .orElseThrow(() -> new RecursoNoEncontradoException("No existe el estudiante con id " + id));
    }

    Estudiante obtenerPorUsuario(Long idUsuario) {
        return estudianteRepository.buscarPorUsuario(idUsuario)
                .orElseThrow(() -> new RecursoNoEncontradoException("Tu cuenta no tiene un perfil de estudiante"));
    }
}

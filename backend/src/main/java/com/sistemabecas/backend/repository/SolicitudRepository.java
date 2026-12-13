package com.sistemabecas.backend.repository;

import com.sistemabecas.backend.model.EstadoSolicitud;
import com.sistemabecas.backend.model.Solicitud;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;

import java.util.List;
import java.util.Optional;

public interface SolicitudRepository extends JpaRepository<Solicitud, Long> {

    /** Una sola consulta con JOIN FETCH para evitar el problema N+1 al armar los DTO. */
    @Query("""
            select s from Solicitud s
              join fetch s.estudiante e
              join fetch e.usuario
              join fetch s.convocatoria
             where (:estado is null or s.estado = :estado)
             order by s.fechaSolicitud desc
            """)
    List<Solicitud> listarConDetalle(EstadoSolicitud estado);

    @Query("""
            select s from Solicitud s
              join fetch s.estudiante e
              join fetch e.usuario
              join fetch s.convocatoria
             where e.idEstudiante = :idEstudiante
             order by s.fechaSolicitud desc
            """)
    List<Solicitud> listarDeEstudiante(Long idEstudiante);

    @Query("""
            select s from Solicitud s
              join fetch s.estudiante e
              join fetch e.usuario
              join fetch s.convocatoria
             where s.idSolicitud = :id
            """)
    Optional<Solicitud> buscarConDetalle(Long id);

    boolean existsByEstudianteIdEstudianteAndConvocatoriaIdConvocatoria(Long idEstudiante, Long idConvocatoria);

    boolean existsByConvocatoriaIdConvocatoria(Long idConvocatoria);

    long countByEstado(EstadoSolicitud estado);
}

package com.sistemabecas.backend.repository;

import com.sistemabecas.backend.model.Convocatoria;
import com.sistemabecas.backend.model.EstadoConvocatoria;
import jakarta.persistence.LockModeType;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Lock;
import org.springframework.data.jpa.repository.Query;

import java.util.List;
import java.util.Optional;

public interface ConvocatoriaRepository extends JpaRepository<Convocatoria, Long> {

    List<Convocatoria> findAllByOrderByFechaInicioDesc();

    List<Convocatoria> findByEstadoOrderByFechaFinAsc(EstadoConvocatoria estado);

    long countByEstado(EstadoConvocatoria estado);

    /**
     * Bloquea la fila de la convocatoria (SELECT ... FOR UPDATE) mientras se aprueba una solicitud,
     * para que dos instancias del backend no rebasen el cupo al aprobar al mismo tiempo.
     */
    @Lock(LockModeType.PESSIMISTIC_WRITE)
    @Query("select c from Convocatoria c where c.idConvocatoria = :id")
    Optional<Convocatoria> bloquearPorId(Long id);
}

package com.sistemabecas.backend.repository;

import com.sistemabecas.backend.model.Beneficiario;
import com.sistemabecas.backend.model.EstadoBeneficiario;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;

import java.util.List;
import java.util.Optional;

public interface BeneficiarioRepository extends JpaRepository<Beneficiario, Long> {

    @Query("""
            select b from Beneficiario b
              join fetch b.solicitud s
              join fetch s.estudiante e
              join fetch e.usuario
              join fetch s.convocatoria
             order by b.fechaAlta desc
            """)
    List<Beneficiario> listarConDetalle();

    @Query("""
            select b from Beneficiario b
              join fetch b.solicitud s
              join fetch s.estudiante e
              join fetch e.usuario u
              join fetch s.convocatoria
             where u.idUsuario = :idUsuario
             order by b.fechaAlta desc
            """)
    List<Beneficiario> listarDeUsuario(Long idUsuario);

    @Query("select count(b) from Beneficiario b where b.solicitud.convocatoria.idConvocatoria = :idConvocatoria and b.estado = :estado")
    long contarPorConvocatoria(Long idConvocatoria, EstadoBeneficiario estado);

    long countByEstado(EstadoBeneficiario estado);

    /** Ocupación de cada convocatoria: [idConvocatoria, titulo, cupo, beneficiarios activos]. */
    @Query("""
            select c.idConvocatoria, c.titulo, c.cupo,
                   (select count(b) from Beneficiario b
                     where b.solicitud.convocatoria = c and b.estado = com.sistemabecas.backend.model.EstadoBeneficiario.ACTIVO)
              from Convocatoria c
             order by c.fechaInicio desc
            """)
    List<Object[]> ocupacionPorConvocatoria();
}

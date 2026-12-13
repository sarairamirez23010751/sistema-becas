package com.sistemabecas.backend.repository;

import com.sistemabecas.backend.model.Estudiante;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;

import java.util.List;
import java.util.Optional;

public interface EstudianteRepository extends JpaRepository<Estudiante, Long> {

    @Query("select e from Estudiante e join fetch e.usuario order by e.usuario.nombre")
    List<Estudiante> listarConUsuario();

    @Query("select e from Estudiante e join fetch e.usuario u where u.idUsuario = :idUsuario")
    Optional<Estudiante> buscarPorUsuario(Long idUsuario);

    boolean existsByNumeroControl(String numeroControl);
}

package com.sistemabecas.backend.model;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;

@Entity
@Table(name = "convocatorias")
public class Convocatoria {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_convocatoria")
    private Long idConvocatoria;

    @Column(nullable = false, length = 150)
    private String titulo;

    @Column(nullable = false, columnDefinition = "text")
    private String descripcion;

    @Enumerated(EnumType.STRING)
    @Column(name = "tipo_apoyo", nullable = false, length = 20)
    private TipoApoyo tipoApoyo;

    @Column(name = "fecha_inicio", nullable = false)
    private LocalDate fechaInicio;

    @Column(name = "fecha_fin", nullable = false)
    private LocalDate fechaFin;

    @Column(nullable = false)
    private Integer cupo;

    @Column(name = "promedio_minimo", nullable = false, precision = 5, scale = 2)
    private BigDecimal promedioMinimo = BigDecimal.ZERO;

    @Enumerated(EnumType.STRING)
    @Column(nullable = false, length = 20)
    private EstadoConvocatoria estado = EstadoConvocatoria.ABIERTA;

    @Column(name = "fecha_creacion", nullable = false)
    private LocalDateTime fechaCreacion;

    public Convocatoria() {
    }

    @PrePersist
    void alCrear() {
        if (fechaCreacion == null) {
            fechaCreacion = LocalDateTime.now();
        }
    }

    /** Una convocatoria acepta solicitudes si está ABIERTA y la fecha actual está dentro del periodo. */
    public boolean aceptaSolicitudes(LocalDate hoy) {
        return estado == EstadoConvocatoria.ABIERTA
                && !hoy.isBefore(fechaInicio)
                && !hoy.isAfter(fechaFin);
    }

    public Long getIdConvocatoria() { return idConvocatoria; }
    public void setIdConvocatoria(Long idConvocatoria) { this.idConvocatoria = idConvocatoria; }
    public String getTitulo() { return titulo; }
    public void setTitulo(String titulo) { this.titulo = titulo; }
    public String getDescripcion() { return descripcion; }
    public void setDescripcion(String descripcion) { this.descripcion = descripcion; }
    public TipoApoyo getTipoApoyo() { return tipoApoyo; }
    public void setTipoApoyo(TipoApoyo tipoApoyo) { this.tipoApoyo = tipoApoyo; }
    public LocalDate getFechaInicio() { return fechaInicio; }
    public void setFechaInicio(LocalDate fechaInicio) { this.fechaInicio = fechaInicio; }
    public LocalDate getFechaFin() { return fechaFin; }
    public void setFechaFin(LocalDate fechaFin) { this.fechaFin = fechaFin; }
    public Integer getCupo() { return cupo; }
    public void setCupo(Integer cupo) { this.cupo = cupo; }
    public BigDecimal getPromedioMinimo() { return promedioMinimo; }
    public void setPromedioMinimo(BigDecimal promedioMinimo) { this.promedioMinimo = promedioMinimo; }
    public EstadoConvocatoria getEstado() { return estado; }
    public void setEstado(EstadoConvocatoria estado) { this.estado = estado; }
    public LocalDateTime getFechaCreacion() { return fechaCreacion; }
    public void setFechaCreacion(LocalDateTime fechaCreacion) { this.fechaCreacion = fechaCreacion; }
}

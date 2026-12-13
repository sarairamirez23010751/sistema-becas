package com.sistemabecas.backend.model;

import jakarta.persistence.*;
import java.time.LocalDate;

@Entity
@Table(name = "beneficiarios")
public class Beneficiario {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_beneficiario")
    private Long idBeneficiario;

    /** Cada beneficiario nace de exactamente una solicitud aprobada (1:1). */
    @OneToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "id_solicitud", nullable = false, unique = true)
    private Solicitud solicitud;

    @Column(name = "fecha_alta", nullable = false)
    private LocalDate fechaAlta;

    @Column(name = "fecha_fin_vigencia", nullable = false)
    private LocalDate fechaFinVigencia;

    @Enumerated(EnumType.STRING)
    @Column(nullable = false, length = 20)
    private EstadoBeneficiario estado = EstadoBeneficiario.ACTIVO;

    @Column(name = "motivo_baja", length = 300)
    private String motivoBaja;

    public Beneficiario() {
    }

    public Long getIdBeneficiario() { return idBeneficiario; }
    public void setIdBeneficiario(Long idBeneficiario) { this.idBeneficiario = idBeneficiario; }
    public Solicitud getSolicitud() { return solicitud; }
    public void setSolicitud(Solicitud solicitud) { this.solicitud = solicitud; }
    public LocalDate getFechaAlta() { return fechaAlta; }
    public void setFechaAlta(LocalDate fechaAlta) { this.fechaAlta = fechaAlta; }
    public LocalDate getFechaFinVigencia() { return fechaFinVigencia; }
    public void setFechaFinVigencia(LocalDate fechaFinVigencia) { this.fechaFinVigencia = fechaFinVigencia; }
    public EstadoBeneficiario getEstado() { return estado; }
    public void setEstado(EstadoBeneficiario estado) { this.estado = estado; }
    public String getMotivoBaja() { return motivoBaja; }
    public void setMotivoBaja(String motivoBaja) { this.motivoBaja = motivoBaja; }
}

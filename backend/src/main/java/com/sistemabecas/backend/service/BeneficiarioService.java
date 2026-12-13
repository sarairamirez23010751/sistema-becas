package com.sistemabecas.backend.service;

import com.sistemabecas.backend.dto.BajaDTO;
import com.sistemabecas.backend.dto.BeneficiarioDTO;
import com.sistemabecas.backend.exception.RecursoNoEncontradoException;
import com.sistemabecas.backend.exception.ReglaNegocioException;
import com.sistemabecas.backend.model.EstadoBeneficiario;
import com.sistemabecas.backend.repository.BeneficiarioRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
public class BeneficiarioService {

    private final BeneficiarioRepository beneficiarioRepository;

    public BeneficiarioService(BeneficiarioRepository beneficiarioRepository) {
        this.beneficiarioRepository = beneficiarioRepository;
    }

    @Transactional(readOnly = true)
    public List<BeneficiarioDTO> listar() {
        return beneficiarioRepository.listarConDetalle().stream().map(BeneficiarioDTO::de).toList();
    }

    @Transactional(readOnly = true)
    public List<BeneficiarioDTO> mios(Long idUsuario) {
        return beneficiarioRepository.listarDeUsuario(idUsuario).stream().map(BeneficiarioDTO::de).toList();
    }

    /** RN-08: la baja conserva el registro (historial) y libera el lugar del cupo. */
    @Transactional
    public BeneficiarioDTO darDeBaja(Long id, BajaDTO dto) {
        var b = beneficiarioRepository.findById(id)
                .orElseThrow(() -> new RecursoNoEncontradoException("No existe el beneficiario con id " + id));
        if (b.getEstado() == EstadoBeneficiario.BAJA) {
            throw new ReglaNegocioException("El beneficiario ya está dado de baja");
        }
        b.setEstado(EstadoBeneficiario.BAJA);
        b.setMotivoBaja(dto.motivo().trim());
        return BeneficiarioDTO.de(b);
    }
}

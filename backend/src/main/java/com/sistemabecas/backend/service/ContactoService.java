package com.sistemabecas.backend.service;

import com.sistemabecas.backend.dto.MensajeContactoDTO;
import com.sistemabecas.backend.dto.MensajeContactoRespuestaDTO;
import com.sistemabecas.backend.exception.RecursoNoEncontradoException;
import com.sistemabecas.backend.model.MensajeContacto;
import com.sistemabecas.backend.repository.MensajeContactoRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
public class ContactoService {

    private final MensajeContactoRepository repository;

    public ContactoService(MensajeContactoRepository repository) {
        this.repository = repository;
    }

    @Transactional
    public MensajeContactoRespuestaDTO enviar(MensajeContactoDTO dto) {
        var m = new MensajeContacto();
        m.setNombre(dto.nombre().trim());
        m.setCorreo(dto.correo().trim().toLowerCase());
        m.setTipo(dto.tipo());
        m.setAsunto(dto.asunto().trim());
        m.setMensaje(dto.mensaje().trim());
        return MensajeContactoRespuestaDTO.de(repository.save(m));
    }

    @Transactional(readOnly = true)
    public List<MensajeContactoRespuestaDTO> listar() {
        return repository.findAllByOrderByFechaEnvioDesc().stream().map(MensajeContactoRespuestaDTO::de).toList();
    }

    @Transactional
    public MensajeContactoRespuestaDTO marcarAtendido(Long id) {
        var m = repository.findById(id)
                .orElseThrow(() -> new RecursoNoEncontradoException("No existe el mensaje con id " + id));
        m.setAtendido(true);
        return MensajeContactoRespuestaDTO.de(m);
    }
}

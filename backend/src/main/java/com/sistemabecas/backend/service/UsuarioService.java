package com.sistemabecas.backend.service;

import com.sistemabecas.backend.dto.UsuarioRegistroDTO;
import com.sistemabecas.backend.dto.UsuarioRespuestaDTO;
import com.sistemabecas.backend.exception.RecursoNoEncontradoException;
import com.sistemabecas.backend.exception.ReglaNegocioException;
import com.sistemabecas.backend.model.Rol;
import com.sistemabecas.backend.model.Usuario;
import com.sistemabecas.backend.repository.EstudianteRepository;
import com.sistemabecas.backend.repository.UsuarioRepository;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
public class UsuarioService {

    private final UsuarioRepository usuarioRepository;
    private final EstudianteRepository estudianteRepository;
    private final PasswordEncoder passwordEncoder;

    public UsuarioService(UsuarioRepository usuarioRepository, EstudianteRepository estudianteRepository,
                          PasswordEncoder passwordEncoder) {
        this.usuarioRepository = usuarioRepository;
        this.estudianteRepository = estudianteRepository;
        this.passwordEncoder = passwordEncoder;
    }

    @Transactional(readOnly = true)
    public List<UsuarioRespuestaDTO> listar() {
        return usuarioRepository.findAll().stream()
                .sorted((a, b) -> a.getIdUsuario().compareTo(b.getIdUsuario()))
                .map(UsuarioRespuestaDTO::de).toList();
    }

    @Transactional(readOnly = true)
    public UsuarioRespuestaDTO buscar(Long id) {
        return UsuarioRespuestaDTO.de(obtener(id));
    }

    Usuario obtener(Long id) {
        return usuarioRepository.findById(id)
                .orElseThrow(() -> new RecursoNoEncontradoException("No existe el usuario con id " + id));
    }

    /** Alta por el administrador (cuentas de administrador; los estudiantes se registran solos). */
    @Transactional
    public UsuarioRespuestaDTO guardar(UsuarioRegistroDTO dto) {
        String correo = dto.correo().trim().toLowerCase();
        if (usuarioRepository.existsByCorreoIgnoreCase(correo)) {
            throw new ReglaNegocioException("Ya existe un usuario con el correo " + correo);
        }
        if (dto.contrasena() == null || dto.contrasena().isBlank()) {
            throw new ReglaNegocioException("La contraseña es obligatoria al crear un usuario");
        }
        if (dto.rol() == Rol.ESTUDIANTE) {
            throw new ReglaNegocioException("Los estudiantes se registran desde la página de registro, con su número de control");
        }
        var u = new Usuario();
        u.setNombre(dto.nombre().trim());
        u.setCorreo(correo);
        u.setContrasena(passwordEncoder.encode(dto.contrasena()));
        u.setRol(dto.rol());
        u.setActivo(dto.activo() == null || dto.activo());
        return UsuarioRespuestaDTO.de(usuarioRepository.save(u));
    }

    @Transactional
    public UsuarioRespuestaDTO actualizar(Long id, UsuarioRegistroDTO dto, Long idSolicitante) {
        var u = obtener(id);
        String correo = dto.correo().trim().toLowerCase();
        if (usuarioRepository.existsByCorreoIgnoreCaseAndIdUsuarioNot(correo, id)) {
            throw new ReglaNegocioException("Ya existe otro usuario con el correo " + correo);
        }
        if (dto.rol() != u.getRol()) {
            throw new ReglaNegocioException("El rol de un usuario no se puede cambiar");
        }
        boolean activo = dto.activo() == null || dto.activo();
        if (id.equals(idSolicitante) && !activo) {
            throw new ReglaNegocioException("No puedes desactivar tu propia cuenta");
        }
        u.setNombre(dto.nombre().trim());
        u.setCorreo(correo);
        u.setActivo(activo);
        if (dto.contrasena() != null && !dto.contrasena().isBlank()) {
            u.setContrasena(passwordEncoder.encode(dto.contrasena()));
        }
        return UsuarioRespuestaDTO.de(u);
    }

    @Transactional
    public void eliminar(Long id, Long idSolicitante) {
        var u = obtener(id);
        if (id.equals(idSolicitante)) {
            throw new ReglaNegocioException("No puedes eliminar tu propia cuenta");
        }
        if (u.getRol() == Rol.ADMIN && usuarioRepository.countByRol(Rol.ADMIN) <= 1) {
            throw new ReglaNegocioException("Debe quedar al menos un administrador");
        }
        // Si es estudiante, su perfil, solicitudes y beneficios se eliminan en cascada (ON DELETE CASCADE)
        estudianteRepository.buscarPorUsuario(id).ifPresent(estudianteRepository::delete);
        usuarioRepository.delete(u);
    }
}

package com.sistemabecas.backend.service;

import com.sistemabecas.backend.dto.LoginDTO;
import com.sistemabecas.backend.dto.LoginRespuestaDTO;
import com.sistemabecas.backend.dto.RegistroEstudianteDTO;
import com.sistemabecas.backend.dto.UsuarioRespuestaDTO;
import com.sistemabecas.backend.exception.ReglaNegocioException;
import com.sistemabecas.backend.model.Estudiante;
import com.sistemabecas.backend.model.Rol;
import com.sistemabecas.backend.model.Usuario;
import com.sistemabecas.backend.repository.EstudianteRepository;
import com.sistemabecas.backend.repository.UsuarioRepository;
import org.springframework.security.authentication.BadCredentialsException;
import org.springframework.security.authentication.DisabledException;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDateTime;

@Service
public class AuthService {

    /** Mismo mensaje para correo inexistente y contraseña incorrecta: no revela qué correos existen. */
    private static final String CREDENCIALES_INVALIDAS = "Correo o contraseña incorrectos";

    private final UsuarioRepository usuarioRepository;
    private final EstudianteRepository estudianteRepository;
    private final PasswordEncoder passwordEncoder;
    private final TokenService tokenService;

    public AuthService(UsuarioRepository usuarioRepository, EstudianteRepository estudianteRepository,
                       PasswordEncoder passwordEncoder, TokenService tokenService) {
        this.usuarioRepository = usuarioRepository;
        this.estudianteRepository = estudianteRepository;
        this.passwordEncoder = passwordEncoder;
        this.tokenService = tokenService;
    }

    @Transactional(readOnly = true)
    public LoginRespuestaDTO login(LoginDTO dto) {
        Usuario u = usuarioRepository.findByCorreoIgnoreCase(dto.correo().trim())
                .orElseThrow(() -> new BadCredentialsException(CREDENCIALES_INVALIDAS));
        if (!passwordEncoder.matches(dto.contrasena(), u.getContrasena())) {
            throw new BadCredentialsException(CREDENCIALES_INVALIDAS);
        }
        if (!u.isActivo()) {
            throw new DisabledException("Tu cuenta está desactivada. Comunícate con la coordinación de becas.");
        }
        return new LoginRespuestaDTO(tokenService.generar(u), tokenService.segundosVigencia(), UsuarioRespuestaDTO.de(u));
    }

    /** Registro público del estudiante: crea usuario (rol ESTUDIANTE) y perfil en una sola transacción. */
    @Transactional
    public LoginRespuestaDTO registrar(RegistroEstudianteDTO dto) {
        String correo = dto.correo().trim().toLowerCase();
        if (usuarioRepository.existsByCorreoIgnoreCase(correo)) {
            throw new ReglaNegocioException("Ya existe una cuenta con ese correo");
        }
        if (estudianteRepository.existsByNumeroControl(dto.numeroControl())) {
            throw new ReglaNegocioException("Ya existe una cuenta con ese número de control");
        }
        var u = new Usuario();
        u.setNombre(dto.nombre().trim());
        u.setCorreo(correo);
        u.setContrasena(passwordEncoder.encode(dto.contrasena()));
        u.setRol(Rol.ESTUDIANTE);
        u.setAceptoPrivacidad(true);
        u.setFechaAceptacionPrivacidad(LocalDateTime.now());
        usuarioRepository.save(u);

        var e = new Estudiante();
        e.setUsuario(u);
        e.setNumeroControl(dto.numeroControl());
        e.setCarrera(dto.carrera().trim());
        e.setSemestre(dto.semestre());
        e.setPromedio(dto.promedio());
        e.setTelefono(dto.telefono() == null || dto.telefono().isBlank() ? null : dto.telefono());
        estudianteRepository.save(e);

        return new LoginRespuestaDTO(tokenService.generar(u), tokenService.segundosVigencia(), UsuarioRespuestaDTO.de(u));
    }

    @Transactional(readOnly = true)
    public UsuarioRespuestaDTO perfil(Long idUsuario) {
        return usuarioRepository.findById(idUsuario).map(UsuarioRespuestaDTO::de)
                .orElseThrow(() -> new BadCredentialsException("La cuenta ya no existe"));
    }
}

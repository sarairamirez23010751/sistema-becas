package com.sistemabecas.backend.config;

import com.sistemabecas.backend.model.*;
import com.sistemabecas.backend.repository.*;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.ApplicationArguments;
import org.springframework.boot.ApplicationRunner;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Component;
import org.springframework.transaction.PlatformTransactionManager;
import org.springframework.transaction.support.TransactionTemplate;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.Random;

/**
 * Crea el administrador inicial y, si se pide (DATOS_DEMO=true), datos de demostración.
 * Las contraseñas llegan por variables de entorno: no hay credenciales escritas en el código.
 * Con dos instancias arrancando a la vez, la restricción UNIQUE del correo evita duplicados.
 */
@Component
public class DataInitializer implements ApplicationRunner {

    private static final Logger log = LoggerFactory.getLogger(DataInitializer.class);

    private static final String[] NOMBRES = {"Ana", "Luis", "María", "José", "Fernanda", "Carlos", "Valeria", "Jorge",
            "Daniela", "Miguel", "Sofía", "Diego", "Camila", "Ricardo", "Paola", "Andrés", "Lucía", "Emilio",
            "Regina", "Hugo"};
    private static final String[] APELLIDOS = {"Hernández", "García", "Martínez", "López", "González", "Pérez",
            "Rodríguez", "Sánchez", "Ramírez", "Cruz", "Flores", "Gómez", "Morales", "Vázquez", "Reyes"};
    private static final String[] CARRERAS = {"Ingeniería Informática", "Ingeniería en Sistemas Computacionales",
            "Ingeniería Industrial", "Ingeniería Química", "Ingeniería en Gestión Empresarial", "Ingeniería Electrónica"};

    private final UsuarioRepository usuarioRepository;
    private final EstudianteRepository estudianteRepository;
    private final ConvocatoriaRepository convocatoriaRepository;
    private final SolicitudRepository solicitudRepository;
    private final BeneficiarioRepository beneficiarioRepository;
    private final PasswordEncoder passwordEncoder;
    private final TransactionTemplate tx;

    @Value("${app.admin.correo}")
    private String adminCorreo;
    @Value("${app.admin.contrasena}")
    private String adminContrasena;
    @Value("${app.demo.habilitado}")
    private boolean demo;
    @Value("${app.demo.contrasena}")
    private String demoContrasena;

    public DataInitializer(UsuarioRepository usuarioRepository, EstudianteRepository estudianteRepository,
                           ConvocatoriaRepository convocatoriaRepository, SolicitudRepository solicitudRepository,
                           BeneficiarioRepository beneficiarioRepository, PasswordEncoder passwordEncoder,
                           PlatformTransactionManager transactionManager) {
        this.usuarioRepository = usuarioRepository;
        this.estudianteRepository = estudianteRepository;
        this.convocatoriaRepository = convocatoriaRepository;
        this.solicitudRepository = solicitudRepository;
        this.beneficiarioRepository = beneficiarioRepository;
        this.passwordEncoder = passwordEncoder;
        this.tx = new TransactionTemplate(transactionManager);
    }

    @Override
    public void run(ApplicationArguments args) {
        try {
            // Cada carga en su propia transacción: si algo falla, no queda a medias
            tx.executeWithoutResult(t -> crearAdministrador());
            if (demo) {
                tx.executeWithoutResult(t -> crearDatosDemo());
            }
        } catch (Exception e) {
            // Otra instancia pudo crear los datos al mismo tiempo; no es un error fatal
            log.warn("No se cargaron los datos iniciales en esta instancia: {}", e.getMessage());
        }
    }

    void crearAdministrador() {
        if (usuarioRepository.countByRol(Rol.ADMIN) > 0) {
            return;
        }
        if (adminCorreo.isBlank() || adminContrasena.isBlank()) {
            log.warn("No hay administrador: define ADMIN_CORREO y ADMIN_CONTRASENA para crearlo");
            return;
        }
        var u = new Usuario();
        u.setNombre("Coordinación de Becas");
        u.setCorreo(adminCorreo.trim().toLowerCase());
        u.setContrasena(passwordEncoder.encode(adminContrasena));
        u.setRol(Rol.ADMIN);
        u.setAceptoPrivacidad(true);
        u.setFechaAceptacionPrivacidad(LocalDateTime.now());
        usuarioRepository.save(u);
        log.info("Administrador inicial creado: {}", u.getCorreo());
    }

    void crearDatosDemo() {
        if (convocatoriaRepository.count() > 0) {
            return;
        }
        if (demoContrasena == null || demoContrasena.length() < 8) {
            log.warn("DATOS_DEMO=true pero falta DEMO_CONTRASENA (mínimo 8 caracteres)");
            return;
        }
        LocalDate hoy = LocalDate.now();
        var c1 = convocatoria("Comedor estudiantil enero–junio 2027",
                "Apoyo de comida diaria en el comedor del instituto para estudiantes con necesidad económica comprobada.",
                TipoApoyo.COMIDA, hoy.minusDays(10), hoy.plusDays(30), 25, "70", EstadoConvocatoria.ABIERTA);
        var c2 = convocatoria("Desayunos escolares 2027",
                "Desayuno nutritivo de lunes a viernes para estudiantes de primer a cuarto semestre.",
                TipoApoyo.DESAYUNO, hoy.minusDays(5), hoy.plusDays(45), 40, "0", EstadoConvocatoria.ABIERTA);
        var c3 = convocatoria("Despensa mensual agosto–diciembre 2026",
                "Entrega mensual de despensa básica para estudiantes foráneos con dependientes económicos.",
                TipoApoyo.DESPENSA, hoy.minusDays(120), hoy.minusDays(60), 15, "75", EstadoConvocatoria.CERRADA);
        convocatoria("Vales de alimentos para titulación",
                "Vales de alimentos para estudiantes de último semestre durante su residencia profesional.",
                TipoApoyo.VALE, hoy.plusDays(15), hoy.plusDays(60), 20, "80", EstadoConvocatoria.ABIERTA);

        String hash = passwordEncoder.encode(demoContrasena);
        Random r = new Random(42);
        for (int i = 1; i <= 60; i++) {
            var u = new Usuario();
            u.setNombre(NOMBRES[r.nextInt(NOMBRES.length)] + " " + APELLIDOS[r.nextInt(APELLIDOS.length)] + " "
                    + APELLIDOS[r.nextInt(APELLIDOS.length)]);
            u.setCorreo("estudiante%02d@becas.demo".formatted(i));
            u.setContrasena(hash);
            u.setRol(Rol.ESTUDIANTE);
            u.setAceptoPrivacidad(true);
            u.setFechaAceptacionPrivacidad(LocalDateTime.now());
            usuarioRepository.save(u);

            var e = new Estudiante();
            e.setUsuario(u);
            e.setNumeroControl("%08d".formatted(23010000 + i));
            e.setCarrera(CARRERAS[r.nextInt(CARRERAS.length)]);
            e.setSemestre(1 + r.nextInt(9));
            e.setPromedio(BigDecimal.valueOf(70 + r.nextInt(3000) / 100.0).setScale(2, java.math.RoundingMode.HALF_UP));
            estudianteRepository.save(e);

            if (i <= 45) {
                Convocatoria c = i % 3 == 0 ? c3 : (i % 2 == 0 ? c2 : c1);
                if (e.getPromedio().compareTo(c.getPromedioMinimo()) < 0) {
                    c = c2;
                }
                var s = new Solicitud();
                s.setEstudiante(e);
                s.setConvocatoria(c);
                s.setMotivo("Mi familia tiene ingresos limitados y el apoyo me permitiría concentrarme en mis estudios.");
                s.setIngresoFamiliarMensual(BigDecimal.valueOf(3000 + r.nextInt(9000)));
                s.setDependientes(r.nextInt(5));
                s.setFechaSolicitud(LocalDateTime.now().minusDays(r.nextInt(9) + 1));
                if (c == c3 || i % 4 == 0) {
                    s.setEstado(i % 5 == 0 ? EstadoSolicitud.RECHAZADA : EstadoSolicitud.APROBADA);
                    s.setFechaResolucion(LocalDateTime.now().minusDays(1));
                    if (s.getEstado() == EstadoSolicitud.RECHAZADA) {
                        s.setObservaciones("Documentación incompleta: falta comprobante de ingresos.");
                    }
                }
                solicitudRepository.save(s);
                if (s.getEstado() == EstadoSolicitud.APROBADA) {
                    var b = new Beneficiario();
                    b.setSolicitud(s);
                    b.setFechaAlta(hoy.minusDays(1));
                    b.setFechaFinVigencia(hoy.plusMonths(6));
                    beneficiarioRepository.save(b);
                }
            }
        }
        log.info("Datos de demostración creados (4 convocatorias, 60 estudiantes, 45 solicitudes)");
    }

    private Convocatoria convocatoria(String titulo, String descripcion, TipoApoyo tipo, LocalDate inicio,
                                      LocalDate fin, int cupo, String promedio, EstadoConvocatoria estado) {
        var c = new Convocatoria();
        c.setTitulo(titulo);
        c.setDescripcion(descripcion);
        c.setTipoApoyo(tipo);
        c.setFechaInicio(inicio);
        c.setFechaFin(fin);
        c.setCupo(cupo);
        c.setPromedioMinimo(new BigDecimal(promedio));
        c.setEstado(estado);
        return convocatoriaRepository.save(c);
    }
}

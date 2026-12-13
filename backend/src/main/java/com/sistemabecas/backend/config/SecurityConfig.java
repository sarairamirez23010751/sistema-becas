package com.sistemabecas.backend.config;

import com.nimbusds.jose.jwk.source.ImmutableSecret;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.http.HttpMethod;
import org.springframework.security.config.Customizer;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.http.SessionCreationPolicy;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.security.oauth2.jose.jws.MacAlgorithm;
import org.springframework.security.oauth2.jwt.JwtDecoder;
import org.springframework.security.oauth2.jwt.JwtEncoder;
import org.springframework.security.oauth2.jwt.NimbusJwtDecoder;
import org.springframework.security.oauth2.jwt.NimbusJwtEncoder;
import org.springframework.security.oauth2.server.resource.authentication.JwtAuthenticationConverter;
import org.springframework.security.oauth2.server.resource.authentication.JwtGrantedAuthoritiesConverter;
import org.springframework.security.web.SecurityFilterChain;
import org.springframework.web.cors.CorsConfiguration;
import org.springframework.web.cors.CorsConfigurationSource;
import org.springframework.web.cors.UrlBasedCorsConfigurationSource;

import javax.crypto.SecretKey;
import javax.crypto.spec.SecretKeySpec;
import java.nio.charset.StandardCharsets;
import java.util.Arrays;
import java.util.List;

/**
 * Seguridad de la API:
 * - Sin sesiones en el servidor (STATELESS): cada petición trae un JWT en el encabezado Authorization.
 *   Por eso cualquiera de las instancias detrás de Nginx puede atenderla.
 * - CSRF desactivado porque el token no viaja en cookies.
 * - Reglas de acceso por rol (ADMIN / ESTUDIANTE).
 */
@Configuration
public class SecurityConfig {

    @Value("${app.jwt.secreto}")
    private String secreto;

    @Value("${app.cors.origenes}")
    private String origenes;

    @Bean
    public SecurityFilterChain filtroSeguridad(HttpSecurity http, ManejadorErroresSeguridad errores) throws Exception {
        http
            .csrf(csrf -> csrf.disable())
            .cors(Customizer.withDefaults())
            .sessionManagement(s -> s.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
            .authorizeHttpRequests(auth -> auth
                .requestMatchers(HttpMethod.OPTIONS, "/**").permitAll()
                // Públicos
                .requestMatchers(HttpMethod.GET, "/", "/api/salud", "/error").permitAll()
                .requestMatchers(HttpMethod.POST, "/api/auth/login", "/api/auth/registro").permitAll()
                .requestMatchers(HttpMethod.POST, "/api/contacto").permitAll()
                .requestMatchers(HttpMethod.GET, "/api/convocatorias", "/api/convocatorias/*").permitAll()
                // Solo estudiantes
                .requestMatchers("/api/estudiantes/mi-perfil").hasRole("ESTUDIANTE")
                .requestMatchers(HttpMethod.POST, "/api/solicitudes").hasRole("ESTUDIANTE")
                .requestMatchers(HttpMethod.GET, "/api/solicitudes/mias").hasRole("ESTUDIANTE")
                .requestMatchers(HttpMethod.PUT, "/api/solicitudes/*/cancelar").hasRole("ESTUDIANTE")
                .requestMatchers(HttpMethod.GET, "/api/beneficiarios/mios").hasRole("ESTUDIANTE")
                // Solo administradores
                .requestMatchers("/api/usuarios/**").hasRole("ADMIN")
                .requestMatchers("/api/estudiantes/**").hasRole("ADMIN")
                .requestMatchers("/api/convocatorias/**").hasRole("ADMIN")
                .requestMatchers("/api/solicitudes/**").hasRole("ADMIN")
                .requestMatchers("/api/beneficiarios/**").hasRole("ADMIN")
                .requestMatchers("/api/contacto/**").hasRole("ADMIN")
                .requestMatchers("/api/estadisticas").hasRole("ADMIN")
                // Cualquier usuario autenticado (perfil propio)
                .anyRequest().authenticated())
            .oauth2ResourceServer(o -> o
                .jwt(jwt -> jwt.jwtAuthenticationConverter(convertidorRoles()))
                .authenticationEntryPoint(errores)
                .accessDeniedHandler(errores))
            .exceptionHandling(e -> e.authenticationEntryPoint(errores).accessDeniedHandler(errores));
        return http.build();
    }

    /** Toma los roles del claim "roles" del token y los convierte en ROLE_ADMIN / ROLE_ESTUDIANTE. */
    private JwtAuthenticationConverter convertidorRoles() {
        var autoridades = new JwtGrantedAuthoritiesConverter();
        autoridades.setAuthoritiesClaimName("roles");
        autoridades.setAuthorityPrefix("ROLE_");
        var convertidor = new JwtAuthenticationConverter();
        convertidor.setJwtGrantedAuthoritiesConverter(autoridades);
        return convertidor;
    }

    /** BCrypt: las contraseñas se guardan como hash con sal, nunca en texto plano. */
    @Bean
    public PasswordEncoder passwordEncoder() {
        return new BCryptPasswordEncoder();
    }

    private SecretKey clave() {
        byte[] bytes = secreto.getBytes(StandardCharsets.UTF_8);
        if (bytes.length < 32) {
            throw new IllegalStateException("JWT_SECRETO debe tener al menos 32 caracteres");
        }
        return new SecretKeySpec(bytes, "HmacSHA256");
    }

    @Bean
    public JwtEncoder jwtEncoder() {
        return new NimbusJwtEncoder(new ImmutableSecret<>(clave()));
    }

    @Bean
    public JwtDecoder jwtDecoder() {
        return NimbusJwtDecoder.withSecretKey(clave()).macAlgorithm(MacAlgorithm.HS256).build();
    }

    /**
     * CORS: solo los orígenes configurados (frontend local o el dominio de producción)
     * y los métodos que usa la aplicación, incluido el preflight (OPTIONS) de PUT y DELETE.
     */
    @Bean
    public CorsConfigurationSource corsConfigurationSource() {
        var config = new CorsConfiguration();
        config.setAllowedOrigins(Arrays.stream(origenes.split(",")).map(String::trim).filter(s -> !s.isEmpty()).toList());
        config.setAllowedMethods(List.of("GET", "POST", "PUT", "DELETE", "OPTIONS"));
        config.setAllowedHeaders(List.of("Authorization", "Content-Type"));
        config.setExposedHeaders(List.of("X-Instancia"));
        config.setMaxAge(3600L);
        var fuente = new UrlBasedCorsConfigurationSource();
        fuente.registerCorsConfiguration("/**", config);
        return fuente;
    }
}

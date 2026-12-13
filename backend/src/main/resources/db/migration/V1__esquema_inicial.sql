-- Sistema de Becas Alimenticias: esquema inicial
-- Restricciones de integridad: PK, FK, UNIQUE, NOT NULL y CHECK

CREATE TABLE usuarios (
    id_usuario                   BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre                       VARCHAR(120) NOT NULL,
    correo                       VARCHAR(150) NOT NULL,
    contrasena                   VARCHAR(100) NOT NULL,              -- hash BCrypt, nunca texto plano
    rol                          VARCHAR(20)  NOT NULL,
    activo                       BOOLEAN      NOT NULL DEFAULT TRUE,
    acepto_privacidad            BOOLEAN      NOT NULL DEFAULT FALSE,
    fecha_aceptacion_privacidad  TIMESTAMP,
    fecha_registro               TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_usuarios_correo UNIQUE (correo),
    CONSTRAINT ck_usuarios_rol CHECK (rol IN ('ADMIN', 'ESTUDIANTE'))
);

CREATE TABLE estudiantes (
    id_estudiante   BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_usuario      BIGINT       NOT NULL,
    numero_control  VARCHAR(8)   NOT NULL,
    carrera         VARCHAR(100) NOT NULL,
    semestre        INTEGER      NOT NULL,
    promedio        NUMERIC(5,2) NOT NULL,
    telefono        VARCHAR(15),
    CONSTRAINT uq_estudiantes_usuario UNIQUE (id_usuario),
    CONSTRAINT uq_estudiantes_numero_control UNIQUE (numero_control),
    CONSTRAINT fk_estudiantes_usuario FOREIGN KEY (id_usuario)
        REFERENCES usuarios (id_usuario) ON DELETE CASCADE,
    CONSTRAINT ck_estudiantes_numero_control CHECK (numero_control ~ '^[0-9]{8}$'),
    CONSTRAINT ck_estudiantes_semestre CHECK (semestre BETWEEN 1 AND 14),
    CONSTRAINT ck_estudiantes_promedio CHECK (promedio BETWEEN 0 AND 100)
);

CREATE TABLE convocatorias (
    id_convocatoria  BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    titulo           VARCHAR(150) NOT NULL,
    descripcion      TEXT         NOT NULL,
    tipo_apoyo       VARCHAR(20)  NOT NULL,
    fecha_inicio     DATE         NOT NULL,
    fecha_fin        DATE         NOT NULL,
    cupo             INTEGER      NOT NULL,
    promedio_minimo  NUMERIC(5,2) NOT NULL DEFAULT 0,
    estado           VARCHAR(20)  NOT NULL DEFAULT 'ABIERTA',
    fecha_creacion   TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT ck_convocatorias_tipo CHECK (tipo_apoyo IN ('DESAYUNO', 'COMIDA', 'DESPENSA', 'VALE')),
    CONSTRAINT ck_convocatorias_estado CHECK (estado IN ('ABIERTA', 'CERRADA')),
    CONSTRAINT ck_convocatorias_cupo CHECK (cupo > 0),
    CONSTRAINT ck_convocatorias_promedio CHECK (promedio_minimo BETWEEN 0 AND 100),
    CONSTRAINT ck_convocatorias_fechas CHECK (fecha_fin >= fecha_inicio)
);

CREATE TABLE solicitudes (
    id_solicitud              BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_estudiante             BIGINT        NOT NULL,
    id_convocatoria           BIGINT        NOT NULL,
    motivo                    TEXT          NOT NULL,
    ingreso_familiar_mensual  NUMERIC(10,2) NOT NULL,
    dependientes              INTEGER       NOT NULL DEFAULT 0,
    estado                    VARCHAR(20)   NOT NULL DEFAULT 'PENDIENTE',
    observaciones             VARCHAR(500),
    fecha_solicitud           TIMESTAMP     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    fecha_resolucion          TIMESTAMP,
    CONSTRAINT uq_solicitudes_estudiante_convocatoria UNIQUE (id_estudiante, id_convocatoria),
    CONSTRAINT fk_solicitudes_estudiante FOREIGN KEY (id_estudiante)
        REFERENCES estudiantes (id_estudiante) ON DELETE CASCADE,
    CONSTRAINT fk_solicitudes_convocatoria FOREIGN KEY (id_convocatoria)
        REFERENCES convocatorias (id_convocatoria) ON DELETE RESTRICT,
    CONSTRAINT ck_solicitudes_estado CHECK (estado IN ('PENDIENTE', 'APROBADA', 'RECHAZADA', 'CANCELADA')),
    CONSTRAINT ck_solicitudes_motivo CHECK (char_length(motivo) >= 20),
    CONSTRAINT ck_solicitudes_ingreso CHECK (ingreso_familiar_mensual >= 0),
    CONSTRAINT ck_solicitudes_dependientes CHECK (dependientes BETWEEN 0 AND 20)
);

CREATE TABLE beneficiarios (
    id_beneficiario     BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_solicitud        BIGINT       NOT NULL,
    fecha_alta          DATE         NOT NULL DEFAULT CURRENT_DATE,
    fecha_fin_vigencia  DATE         NOT NULL,
    estado              VARCHAR(20)  NOT NULL DEFAULT 'ACTIVO',
    motivo_baja         VARCHAR(300),
    CONSTRAINT uq_beneficiarios_solicitud UNIQUE (id_solicitud),
    CONSTRAINT fk_beneficiarios_solicitud FOREIGN KEY (id_solicitud)
        REFERENCES solicitudes (id_solicitud) ON DELETE CASCADE,
    CONSTRAINT ck_beneficiarios_estado CHECK (estado IN ('ACTIVO', 'BAJA')),
    CONSTRAINT ck_beneficiarios_vigencia CHECK (fecha_fin_vigencia >= fecha_alta)
);

CREATE TABLE mensajes_contacto (
    id_mensaje    BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre        VARCHAR(120) NOT NULL,
    correo        VARCHAR(150) NOT NULL,
    tipo          VARCHAR(20)  NOT NULL,
    asunto        VARCHAR(150) NOT NULL,
    mensaje       TEXT         NOT NULL,
    atendido      BOOLEAN      NOT NULL DEFAULT FALSE,
    fecha_envio   TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT ck_mensajes_tipo CHECK (tipo IN ('DUDA', 'QUEJA', 'DERECHOS_ARCO', 'OTRO'))
);

-- Indices para las llaves foraneas y los filtros mas usados
CREATE INDEX ix_solicitudes_convocatoria ON solicitudes (id_convocatoria);
CREATE INDEX ix_solicitudes_estado ON solicitudes (estado);
CREATE INDEX ix_beneficiarios_estado ON beneficiarios (estado);
CREATE INDEX ix_convocatorias_estado ON convocatorias (estado);

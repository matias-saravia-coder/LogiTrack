
-- ==========================================
-- LOGITRACK - ESTRUCTURA DE BASE DE DATOS
-- ==========================================

CREATE TABLE IF NOT EXISTS paquetes (
    codigo VARCHAR(30) PRIMARY KEY,
    destino VARCHAR(120) NOT NULL,
    peso NUMERIC(10, 2) NOT NULL CHECK (peso > 0),
    largo NUMERIC(10, 2) NOT NULL CHECK (largo > 0),
    ancho NUMERIC(10, 2) NOT NULL CHECK (ancho > 0),
    alto NUMERIC(10, 2) NOT NULL CHECK (alto > 0),

    estado VARCHAR(20) NOT NULL DEFAULT 'Pendiente'
        CHECK (
            estado IN (
                'Pendiente',
                U&'En tr\00E1nsito',
                'Entregado',
                'Cancelado'
            )
        ),

    fecha_creacion TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);


CREATE TABLE IF NOT EXISTS historial_estados (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    codigo_paquete VARCHAR(30) NOT NULL,

    estado_anterior VARCHAR(20),
    estado_nuevo VARCHAR(20) NOT NULL,

    fecha_cambio TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_paquete
        FOREIGN KEY (codigo_paquete)
        REFERENCES paquetes(codigo),

    CONSTRAINT chk_estado_nuevo
        CHECK (
            estado_nuevo IN (
                'Pendiente',
                U&'En tr\00E1nsito',
                'Entregado',
                'Cancelado'
            )
        ),

    CONSTRAINT chk_estado_anterior
        CHECK (
            estado_anterior IS NULL
            OR estado_anterior IN (
                'Pendiente',
                U&'En tr\00E1nsito',
                'Entregado',
                'Cancelado'
            )
        )
);


-- Índices para acelerar consultas frecuentes

CREATE INDEX IF NOT EXISTS idx_paquetes_estado
ON paquetes(estado);

CREATE INDEX IF NOT EXISTS idx_paquetes_destino
ON paquetes(destino);

CREATE INDEX IF NOT EXISTS idx_historial_codigo
ON historial_estados(codigo_paquete);

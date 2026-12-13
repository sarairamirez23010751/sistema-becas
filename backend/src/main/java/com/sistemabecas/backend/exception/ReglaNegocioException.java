package com.sistemabecas.backend.exception;

/** Una regla de negocio impide la operación; se responde con HTTP 409. */
public class ReglaNegocioException extends RuntimeException {
    public ReglaNegocioException(String mensaje) {
        super(mensaje);
    }
}

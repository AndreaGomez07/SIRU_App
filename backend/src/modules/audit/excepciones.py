class SiruException(Exception):
    """Excepción base para todas las excepciones del sistema SIRU."""
    pass


class AuditoriaException(SiruException):
    """Excepción base para el módulo de auditoría."""
    pass


class ParametroInvalidoException(AuditoriaException):
    """Se lanza cuando un parámetro obligatorio es nulo o vacío."""
    pass


class EventoNoEncontradoException(AuditoriaException):
    """Se lanza cuando no existe un evento con el ID solicitado."""
    pass


class AuditoriaPersistenciaException(AuditoriaException):
    """Se lanza cuando falla la persistencia de un evento."""
    pass
from datetime import datetime
from enum import Enum
from uuid import UUID

class EventType(Enum):
    """Tipos de evento registrables en el sistema de auditoría."""
    LOGIN = "LOGIN"
    LOGOUT = "LOGOUT"
    MATRICULA = "MATRICULA"
    PAGO = "PAGO"
    ACCESO_HISTORIAL = "ACCESO_HISTORIAL"
    GENERACION_DOCUMENTO = "GENERACION_DOCUMENTO"
    MODIFICACION_DATOS = "MODIFICACION_DATOS"


class EventoAuditoria:
    """
    Representa un evento de auditoría del sistema SIRU.
    Todos sus campos se asignan en construcción y no cambian.
    """

    # ── Atributos ─────────────────────────────────────────
    evento_id: UUID
    tipo: EventType
    detalle: str
    usuario_id: UUID
    timestamp: datetime

    # ── Constructor ───────────────────────────────────────
    def __init__(
        self,
        evento_id: UUID,
        tipo: EventType,
        detalle: str,
        usuario_id: UUID,
        timestamp: datetime
    ):
        pass

    # ── Métodos públicos ──────────────────────────────────
    def to_dict(self) -> dict:
        """Serializa el evento a diccionario para persistencia o reportes."""
        pass


class HistorialEvento:
    """
    Contiene un evento de auditoría y la marca temporal
    de cuándo fue consultado.
    """

    # ── Atributos ─────────────────────────────────────────
    evento: EventoAuditoria
    consultado_en: datetime

    # ── Constructor ───────────────────────────────────────
    def __init__(self, evento: EventoAuditoria, consultado_en: datetime):
        pass


class ReporteAuditoria:
    """Resultado consolidado de una consulta de auditoría."""

    # ── Atributos ─────────────────────────────────────────
    usuario_id: UUID
    recurso: str
    resultado: str
    eventos: list
    generado_en: datetime

    # ── Constructor ───────────────────────────────────────
    def __init__(
        self,
        usuario_id: UUID,
        recurso: str,
        resultado: str,
        eventos: list
    ):
        pass
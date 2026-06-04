from siru.auditoria.modelos import EventoAuditoria, EventType, HistorialEvento, ReporteAuditoria
from siru.auditoria.repositorio import AuditRepositorio

from uuid import UUID

class AuditService:
    """
    Servicio principal del módulo de auditoría del SIRU.
    Registra eventos críticos del sistema y garantiza su trazabilidad.
    La dependencia con el repositorio se inyecta en el constructor
    para desacoplar la lógica de negocio del mecanismo de persistencia.
    """

    # ── Atributos privados ────────────────────────────────
    _repositorio: AuditRepositorio

    # ── Constructor ───────────────────────────────────────
    def __init__(self, repositorio: AuditRepositorio):
        """
        @param repositorio: Implementación de AuditRepositorio. No puede ser None.
        """
        pass

    # ── Métodos públicos ──────────────────────────────────

    def registrar_evento(
        self,
        tipo: EventType,
        detalle: str,
        usuario_id: UUID
    ) -> EventoAuditoria:
        """
        Registra un evento crítico en el sistema de auditoría.

        @param tipo: Tipo del evento según EventType.
        @param detalle: Descripción del evento. No puede ser vacío.
        @param usuario_id: ID del usuario que genera el evento. No puede ser vacío.
        @return: EventoAuditoria persistido con su ID y timestamp asignados.
        @raises ParametroInvalidoException: Si algún parámetro es inválido.
        @raises AuditoriaPersistenciaException: Si falla el almacenamiento.
        """
        pass

    def consultar_trazabilidad(self, evento_id: UUID) -> HistorialEvento:
        """
        Retorna el historial de trazabilidad de un evento por su ID.

        @param evento_id: Identificador único del evento. No puede ser vacío.
        @return: HistorialEvento con el evento y la marca temporal de consulta.
        @raises ParametroInvalidoException: Si evento_id es vacío.
        @raises EventoNoEncontradoException: Si no existe el evento.
        """
        pass

    def generar_reporte(
        self,
        usuario_id: UUID,
        recurso: str,
        resultado: str
    ) -> ReporteAuditoria:
        """
        Genera un reporte consolidado de auditoría para un usuario y recurso.

        @param usuario_id: ID del usuario a reportar. No puede ser vacío.
        @param recurso: Nombre del recurso consultado. No puede ser vacío.
        @param resultado: Descripción del resultado. No puede ser vacío.
        @return: ReporteAuditoria con los eventos encontrados.
        @raises ParametroInvalidoException: Si algún parámetro es inválido.
        """
        pass

    # ── Métodos privados ──────────────────────────────────

    def _validar_parametros_evento(
        self,
        tipo: EventType,
        detalle: str,
        usuario_id: UUID
    ) -> None:
        """Valida tipo, detalle y usuario_id antes de construir el evento."""
        pass

    def _construir_evento(
        self,
        tipo: EventType,
        detalle: str,
        usuario_id: UUID
    ) -> EventoAuditoria:
        """Construye un EventoAuditoria con UUID único y timestamp actual."""
        pass

    def _persistir_evento(self, evento: EventoAuditoria) -> None:
        """
        Persiste el evento en el repositorio.

        @raises AuditoriaPersistenciaException: Si falla el almacenamiento.
        """
        pass

    def _validar_cadena(self, valor: str, nombre_campo: str) -> None:
        """Valida que una cadena no sea nula ni vacía."""
        pass
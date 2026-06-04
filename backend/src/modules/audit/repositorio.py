from abc import ABC, abstractmethod
from siru.auditoria.modelos import EventoAuditoria
from uuid import UUID

class AuditRepositorio(ABC):
    """
    Contrato de persistencia para eventos de auditoría.
    Desacopla la lógica de negocio del mecanismo de almacenamiento.
    No se instancia directamente.
    """

    @abstractmethod
    def guardar(self, evento: EventoAuditoria) -> None:
        """
        Persiste un evento de auditoría.

        @param evento: Evento a guardar. No puede ser None.
        @raises AuditoriaPersistenciaException: Si falla el almacenamiento.
        """
        pass

    @abstractmethod
    def buscar_por_id(self, evento_id: UUID) -> EventoAuditoria:
        """
        Busca un evento por su identificador único.

        @param evento_id: ID del evento. No puede ser vacío.
        @return: EventoAuditoria correspondiente al ID.
        @raises EventoNoEncontradoException: Si no existe el evento.
        """
        pass

    @abstractmethod
    def buscar_por_usuario(self, usuario_id: UUID) -> list:
        """
        Retorna todos los eventos asociados a un usuario.

        @param usuario_id: ID del usuario. No puede ser vacío.
        @return: Lista de EventoAuditoria del usuario.
        """
        pass
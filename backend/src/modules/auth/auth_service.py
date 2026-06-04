class AuthService:
    def __init__(self):
        pass

    def sign_in(self, email, password):
        """Válida las credenciales del usuario.
        Retorna un token de sesión o lanza una excepción.
        """
        pass

    def validate_permissions(self, user_id, role):
        """Verifica si el usuario posee el rol requerido.
        Retorna True o False según corresponda.
        """
        pass
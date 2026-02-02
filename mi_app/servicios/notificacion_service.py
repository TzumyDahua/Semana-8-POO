class NotificacionService:  # <--- Mira bien que el nombre sea este
    @staticmethod
    def enviar_alerta_bienvenida(usuario_nombre):
        print(f"NOTIFICACIÓN: Bienvenido {usuario_nombre}")
        return True

    @staticmethod
    def validar_mensaje(contenido):
        # Mejora: Evita que se envíen notificaciones vacías
        if len(contenido.strip()) == 0:
            print("Error: El contenido de la notificación no puede estar vacío.")
            return False
        return True
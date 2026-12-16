"""Patron Factory: la fabrica crea el tipo de notificacion que se le pida."""


class Notificacion:
    def enviar(self, mensaje):
        raise NotImplementedError


class Email(Notificacion):
    def enviar(self, mensaje):
        return f"Email enviado (simulado): {mensaje}"


class WhatsApp(Notificacion):
    def enviar(self, mensaje):
        return f"WhatsApp enviado (simulado): {mensaje}"


class NotificacionFactory:
    tipos = {"email": Email, "whatsapp": WhatsApp}

    @classmethod
    def crear(cls, tipo):
        if tipo not in cls.tipos:
            raise ValueError(f"Tipo no soportado: {tipo}")
        return cls.tipos[tipo]()


class Telegram(Notificacion):
    def enviar(self, mensaje):
        return f"Telegram enviado (simulado): {mensaje}"


NotificacionFactory.tipos["telegram"] = Telegram

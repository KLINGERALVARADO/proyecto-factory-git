from notificaciones import NotificacionFactory

for tipo in NotificacionFactory.tipos:
    notificacion = NotificacionFactory.crear(tipo)
    print(notificacion.enviar("Hola desde el patron Factory"))

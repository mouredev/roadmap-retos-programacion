from abc import ABC, abstractmethod

# EJERCICIO SIN DIP

# SISTEMA DE BAJO NIVEL
class Switch:
    
    def turn_on(self):
        print("Enciende la lámpara")
        
    def turn_off(self):
            print("Apaga la lámpara")
            
# SISTEMA DE ALTO NIVEL            
class Lamp:
    
    def __init__(self) -> None:
        self.switch = Switch()
          
    def operate(self, command):
        if command == "on":
            self.switch.turn_on()
        elif command == "off":
            self.switch.turn_off()
            
            
lamp = Lamp()
lamp.operate("on")
lamp.operate("off")



# EJERCICIO CON DIP

# 1.- Clase Abstracta
class AbstractSwitch(ABC):
    @abstractmethod
    def turn_on(self):
        ...
    @abstractmethod    
    def turn_off(self):
        ...
        

# 2.- Detalles de bajo nivel que implementan la abstracción
class LampSwitch(AbstractSwitch):
    
    def turn_on(self):
        print("Enciende la lámpara")
        
    def turn_off(self):
        print("Apaga la lámpara")
                            

# 3. Módulo de alto nivel que depende solo de la abstracción
class Lamp:
    
    def __init__(self, switch: AbstractSwitch) -> None:
        self.switch = switch
          
    def operate(self, command):
        if command == "on":
            self.switch.turn_on()
        elif command == "off":
            self.switch.turn_off()


lamp = Lamp(LampSwitch())
lamp.operate("on")
lamp.operate("off")



# DIFICULTAD EXTRA


# 1.- Clase Abstracta
class Notifier(ABC):
    @abstractmethod
    def send(self, message: str):
        ...
        
# 2.- Detalles de bajo nivel que implementan la abstracción        
class EmailNotifier(Notifier):
    def send(self, message: str):
        print(f"Enviando email con texto: {message}")
    
class PushNotifier(Notifier):
    def send(self, message: str):
        print(f"Enviando push con texto: {message}")     

class SmsNotifier(Notifier):
    def send(self, message: str):
        print(f"Enviando Sms con texto: {message}")
        
# Inclusión de Implementación que clase abstracta no conoce        
class FakeNotifier(Notifier):
    def __init__(self):
        self.enviados = []

    def send(self, message: str) -> None:
        self.enviados.append(message)

def test_dip():
    fake = FakeNotifier()
    NotificationService(fake).notify("hola")
    assert fake.enviados == ["hola"]

    # la abstracción no se puede instanciar
    try:
        Notifier()
    except TypeError:
        print("OK: Notifier es abstracta")        
        
        
# 3. Módulo de alto nivel que depende solo de la abstracción        
class NotificationService:
    
    def __init__(self, notifier: Notifier) -> None:
        self.notifier = notifier
    
    def notify(self, message: str):
        self.notifier.send(message)
        
        


        
# Uso
for notifier in (EmailNotifier(), PushNotifier(), SmsNotifier()):
    NotificationService(notifier).notify("Hola Buen Cliente")

# Comprobación del DIP
fake = FakeNotifier()
NotificationService(fake).notify("Hola Buen Cliente")
assert fake.enviados == ["Hola Buen Cliente"]
print("OK: NotificationService funciona con una implementación que no conoce")

test_dip()


"""

# EJEMPLO ADICIONAL

# 1.- Clase Abstracta

class CanalesNotificacion(ABC):
    @abstractmethod
    def enviar(self, mensaje: str) -> None:
        pass
    
    

# 2.- Detalles de bajo nivel que implementan la abstracción

class ServicioEmail(CanalesNotificacion):
    def enviar(self, mensaje: str) -> None:
        print(f"Enviando Email: {mensaje}")
    
class ServicioSms(CanalesNotificacion):
    def enviar(self, mensaje: str) -> None:
        print(f"Enviando Sms: {mensaje}")    
    
class ServicioWhatsapp(CanalesNotificacion):
    def enviar(self, mensaje: str) -> None:
        print(f"Enviando mensaje Whatsapp: {mensaje}") 
        
        
        
# 3. Módulo de alto nivel que depende solo de la abstracción

class Notificador:
    def __init__(self, canal: CanalesNotificacion) -> None:
        self.canal = canal
        
    def alertar(self, mensaje: str) -> None:
        self.canal.enviar(mensaje)
        
# USO

notificador_email = Notificador(ServicioEmail())
notificador_email.alertar("Tu reserva está lista")

Notificador_sms = Notificador(ServicioSms())
Notificador_sms.alertar("Código de verificación : 7777")

notificador_whatasapp = Notificador(ServicioWhatsapp())
notificador_whatasapp.alertar("Tu pedido está en camino")

"""
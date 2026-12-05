"""Autor: Carlos Andres Jaramillo Britto
Ingenieria de Sistemas
Universidad Nacional Abierta y a Distancia
Vicerrectoría Académica y de Investigación
Curso: Programación
Código: 213023
Fase 5 Entrega proyecto de software"""

# importar librerías necesarias
import random
import string  # esta trabaja con cadenas de texto, números y caracteres especiales
from abc import ABC, abstractmethod  # para crear clases abstractas

# 1. EXCEPCIONES PERSONALIZADAS


class ErrorJuego(Exception):
    """Clase base para los errores del juego."""

    pass


class LongitudInvalidaError(ErrorJuego):
    """Se genera cuando la longitud no cumple los requisitos."""

    pass


class DatoNoNumericoError(ErrorJuego):
    """Se genera cuando el usuario ingresa un dato no numérico."""

    pass


class ContrasenaInvalidaError(ErrorJuego):
    """Se genera cuando una contraseña no cumple los requisitos."""

    pass


# 2. CLASE CONTRASENA


class Contrasena:
    """
    Genera contraseñas aleatorias o almacena las ingresadas
    por el jugador y comprueba si cumplen los requisitos.
    """

    # Caracteres especiales permitidos por la guía.
    ESPECIALES = "\u00bf\u00a1?=)(/\u00a8*+-%&$#!."

    def __init__(self, longitud):
        """Recibe y valida la longitud solicitada por el jugador."""

        if isinstance(longitud, bool) or not isinstance(longitud, int):
            raise DatoNoNumericoError("La longitud debe ser un número entero.")

        if longitud < 8:
            raise LongitudInvalidaError("La contraseña debe tener mínimo 8 caracteres.")

        self.__longitud = longitud
        self.__valor = ""

    def generar(self):
        """
        Genera una contraseña aleatoria que contiene
        todos los tipos de caracteres requeridos y no repite.
        """

        mayusculas = string.ascii_uppercase
        minusculas = string.ascii_lowercase
        numeros = string.digits
        especiales = self.ESPECIALES

        caracteres = mayusculas + minusculas + numeros + especiales

        if self.__longitud > len(set(caracteres)):
            raise LongitudInvalidaError(
                "La longitud supera la cantidad de caracteres únicos disponibles."
            )

        # Garantizar al menos un carácter de cada categoría.
        seleccion = [
            random.choice(mayusculas),
            random.choice(minusculas),
            random.choice(numeros),
            random.choice(especiales),
        ]

        # Completar la longitud sin repetir caracteres.
        disponibles = list(set(caracteres) - set(seleccion))

        seleccion.extend(random.sample(disponibles, self.__longitud - 4))

        # Mezclar los caracteres para obtener un orden aleatorio.
        random.shuffle(seleccion)

        self.__valor = "".join(seleccion)

        return self.__valor

    def ingresar(self, valor):
        """Almacena la contraseña escrita por el jugador."""

        if not isinstance(valor, str):
            raise ContrasenaInvalidaError("La contraseña debe ser un texto.")

        self.__valor = valor

    def validar(self):
        """Comprueba todos los requisitos de la contraseña."""

        if not self.__valor:
            raise ContrasenaInvalidaError(
                "Primero debes generar o ingresar una contraseña."
            )

        # Comprobar que tenga la longitud elegida por el jugador.
        if len(self.__valor) != self.__longitud:
            raise ContrasenaInvalidaError(
                f"La contraseña debe tener exactamente "
                f"{self.__longitud} caracteres."
            )

        # Comprobar que solo use caracteres permitidos.
        caracteres = (
            string.ascii_uppercase
            + string.ascii_lowercase
            + string.digits
            + self.ESPECIALES
        )

        if any(c not in caracteres for c in self.__valor):
            raise ContrasenaInvalidaError(
                "La contraseña contiene caracteres no permitidos."
            )

        if not any(c.isupper() for c in self.__valor):
            raise ContrasenaInvalidaError("Falta al menos una letra mayúscula.")

        if not any(c.islower() for c in self.__valor):
            raise ContrasenaInvalidaError("Falta al menos una letra minúscula.")

        if not any(c.isdigit() for c in self.__valor):
            raise ContrasenaInvalidaError("Falta al menos un número.")

        if not any(c in self.ESPECIALES for c in self.__valor):
            raise ContrasenaInvalidaError("Falta un carácter especial.")

        if len(set(self.__valor)) != len(self.__valor):
            raise ContrasenaInvalidaError(
                "La contraseña contiene caracteres repetidos."
            )

        return True


# CLASE ABSTRACTA --> COFRE
class Cofre(ABC):
    """
    Clase abstracta que representa la estructura general
    de los cofres del juego.
    """

    def __init__(self, nombre, recompensa):
        """Inicializa el nombre y los puntos del cofre."""

        # Encapsular los atributos del cofre.
        self.__nombre = nombre
        self.__recompensa = recompensa

    @property
    def nombre(self):
        """Permite consultar el nombre del cofre."""
        return self.__nombre

    @property
    def recompensa(self):
        """Permite consultar los puntos del cofre."""
        return self.__recompensa

    @abstractmethod
    def obtener_recompensa(self):
        """
        Método abstracto que deberán implementar
        los diferentes tipos de cofres.
        """
        pass


# 4. TIPOS DE COFRES
class CofreComun(Cofre):
    """Representa el cofre común que entrega 10 puntos."""

    def __init__(self):
        super().__init__("Común", 10)

    def obtener_recompensa(self):
        return self.recompensa


class CofreRaro(Cofre):
    """Representa el cofre raro que entrega 25 puntos."""

    def __init__(self):
        super().__init__("Raro", 25)

    def obtener_recompensa(self):
        return self.recompensa


class CofreLegendario(Cofre):
    """Representa el cofre legendario que entrega 50 puntos."""

    def __init__(self):
        super().__init__("Legendario", 50)

    def obtener_recompensa(self):
        return self.recompensa


class CofreMaldito(Cofre):
    """Representa el cofre maldito que descuenta 20 puntos."""

    def __init__(self):
        super().__init__("Maldito", -20)

    def obtener_recompensa(self):
        return self.recompensa


# 5. CLASE JUEGOCAZADOR


class JuegoCazador:
    """
    Administra la puntuación y el funcionamiento
    general del juego Cazador de Contraseñas.
    """

    def __init__(self):
        """Inicializa una partida con cero puntos."""

        # Puntuación inicial del jugador.
        self.__puntos = 0

    @property
    def puntos(self):
        """Permite consultar la puntuación acumulada."""
        return self.__puntos

    def actualizar_puntuacion(self, cofre):
        # Suma o resta los puntos según el cofre obtenido.
        # Obtener la recompensa del cofre.
        puntos_obtenidos = cofre.obtener_recompensa()

        # Actualizar la puntuación acumulada.
        self.__puntos += puntos_obtenidos

        return self.__puntos

    def seleccionar_cofre(self, contrasena_valida):
        # Selecciona un cofre según el resultado de la validación de la contraseña.
        # Si la contraseña es válida, elegir un cofre positivo.
        if contrasena_valida:
            cofres_disponibles = [CofreComun(), CofreRaro(), CofreLegendario()]

            return random.choice(cofres_disponibles)

        # Si la contraseña es inválida, asignar el cofre maldito.
        return CofreMaldito()

    def jugar_ronda(self, longitud):
        """
        Ejecuta una ronda del juego:
        permite generar o ingresar una contraseña,
        la valida y asigna el cofre correspondiente.
        """

        # Crear el objeto contraseña.
        contrasena = Contrasena(longitud)

        # Permitir que el jugador elija cómo obtener su contraseña.
        while True:
            print("\n¿CÓMO DESEAS OBTENER TU CONTRASEÑA?")
            print("1. Generar una contraseña aleatoria")
            print("2. Ingresar mi propia contraseña")

            opcion = input("\nSelecciona una opción (1 o 2): ").strip()

            if opcion in ("1", "2"):
                break

            print("\nOpción incorrecta. Selecciona 1 o 2.")

        # Generar o ingresar la contraseña.
        if opcion == "1":
            valor = contrasena.generar()
            print("\nCONTRASEÑA GENERADA:")

        else:
            valor = input("\nIngresa tu propia contraseña: ").strip()
            contrasena.ingresar(valor)
            print("\nCONTRASEÑA INGRESADA:")

        print(valor)

        # Validar la contraseña.
        try:
            contrasena_valida = contrasena.validar()

        except ContrasenaInvalidaError as error:
            contrasena_valida = False
            print("\nCONTRASEÑA INVÁLIDA.")
            print("Motivo:", error)

        else:
            print("\nCONTRASEÑA VÁLIDA.")

        # Seleccionar el cofre correspondiente.
        cofre = self.seleccionar_cofre(contrasena_valida)

        # Actualizar la puntuación.
        puntuacion = self.actualizar_puntuacion(cofre)

        # Mostrar el resultado de la ronda.
        print("\nCOFRE OBTENIDO:", cofre.nombre)
        print("Recompensa:", cofre.obtener_recompensa(), "puntos")
        print("Puntuación acumulada:", puntuacion, "puntos")


# 6. FUNCION PARA SOLICITAR LA LONGITUD


def solicitar_longitud():
    """
    Solicita la longitud de la contraseña.
    Repite la solicitud hasta recibir un dato válido.
    """

    while True:
        try:
            entrada = input("\nIngresa la longitud de la contraseña: ")

            # Convertir el texto ingresado a número entero.
            try:
                longitud = int(entrada)
            except ValueError:
                raise DatoNoNumericoError("Debes ingresar un número entero.")

            # Comprobar la longitud mínima.
            if longitud < 8:
                raise LongitudInvalidaError(
                    "La contraseña debe tener mínimo 8 caracteres."
                )

            # Calcular la cantidad máxima de caracteres únicos.
            caracteres = (
                string.ascii_uppercase
                + string.ascii_lowercase
                + string.digits
                + Contrasena.ESPECIALES
            )

            maximo = len(set(caracteres))

            if longitud > maximo:
                raise LongitudInvalidaError(
                    f"La longitud máxima permitida es {maximo}."
                )

            # Si todo está correcto, devolver la longitud.
            return longitud

        except (DatoNoNumericoError, LongitudInvalidaError) as error:
            print("\n¡Cuidado, cazador!")
            print("Entrada incorrecta:", error)
            print("Inténtalo nuevamente.")


# FUNCION PRINCIPAL DEL JUEGO


def iniciar_juego():
    """Controla el inicio y desarrollo de la partida."""

    # Crear el objeto que administrará la partida.
    juego = JuegoCazador()

    # Mostrar bienvenida e instrucciones.
    print("\n" + "=" * 50)
    print("       BIENVENIDO A CAZADOR DE CONTRASEÑAS")
    print("=" * 50)

    print("\nTu objetivo es generar contraseñas válidas")
    print("para conseguir recompensas en los cofres.")

    print("\nRECOMPENSAS:")
    print("Cofre común:       +10 puntos")
    print("Cofre raro:        +25 puntos")
    print("Cofre legendario:  +50 puntos")
    print("Cofre maldito:     -20 puntos")

    print("\nREGLAS:")
    print("- La contraseña debe tener mínimo 8 caracteres.")
    print("- Debe contener mayúsculas, minúsculas y números.")
    print("- Debe contener al menos un carácter especial.")
    print("- No puede tener caracteres repetidos.")

    # Solicitar la longitud una sola vez.
    longitud = solicitar_longitud()

    print("\n¡Comienza la aventura!")

    # Mantener activa la partida.
    while True:

        # Ejecutar una ronda.
        juego.jugar_ronda(longitud)

        # Preguntar si desea continuar.
        while True:
            respuesta = input("\n¿Deseas jugar otra ronda? (S/N): ").strip().lower()

            if respuesta in ("s", "si", "sí"):
                print("\n¡Vamos por otro cofre, cazador!")
                break

            elif respuesta in ("n", "no"):
                print("\n" + "=" * 50)
                print("             FIN DE LA PARTIDA")
                print("=" * 50)
                print(
                    "Puntuación final:",
                    juego.puntos,
                    "puntos",
                )
                print("\n¡Gracias por jugar!")
                return

            else:
                print("Respuesta incorrecta. Escribe S o N.")


# ============================================================
# EJECUCION DEL PROGRAMA
# ============================================================

if __name__ == "__main__":
    iniciar_juego()

import random
#  Importar el Módulo abc (Requerido para clases abstractas en Python)
from abc import ABC, abstractmethod

#  Definir una Clase Abstracta heredando de ABC
class Personaje(ABC):
    def __init__(self, nombre: str, vida: int, ataque: int, defensa: int):
        self._nombre = nombre
        # Usamos los setters para inicializar y validar los atributos privados
        self.vida = vida
        self._ataque = ataque
        self._defensa = defensa

    # --- GETTERS Y SETTERS (Encapsulamiento) 
    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def vida(self) -> int:
        return self._vida

    @vida.setter
    def vida(self, valor: int):
        # Valida que la vida esté entre 0 y 100
        if valor < 0:
            self._vida = 0
        elif valor > 100:
            self._vida = 100
        else:
            self._vida = valor

    @property
    def ataque(self) -> int:
        return self._ataque

    @ataque.setter
    def ataque(self, valor: int):
        self._ataque = valor

    @property
    def defensa(self) -> int:
        return self._defensa

    @defensa.setter
    def defensa(self, valor: int):
        self._defensa = valor

    # --- MÉTODOS ---
    # Marcamos atacar como método abstracto. 
    # Esto obliga a Guerrero, Mago y Arquero a definir su propia lógica de ataque.
    @abstractmethod
    def atacar(self, objetivo: 'Personaje'):
        """Método abstracto que debe ser implementado por todas las subclases."""
        pass

    def recibir_danio(self, danio: int):
        """Reduce la vida del personaje según el daño recibido."""
        self.vida -= danio
        print(f"💥 {self.nombre} recibe {danio} puntos de daño. (Vida restante: {self.vida}/100)")


#  SUBCLASES ( Crear Clases Concretas que Implementan el Método Abstracto)

class Guerrero(Personaje):
    def __init__(self, nombre: str, vida: int, ataque: int, defensa: int):
        super().__init__(nombre, vida, ataque, defensa)

    def atacar(self, objetivo: Personaje):
        # Habilidad: Incremento del 20% de daño en su ataque base.
        danio_base = self.ataque * 1.2
        danio_final = max(1, int(danio_base - objetivo.defensa))
        
        print(f"⚡ [Guerrero] {self.nombre} invoca el rayo con un 20% de bonus de fuerza!")
        objetivo.recibir_danio(danio_final)


class Mago(Personaje):
    def __init__(self, nombre: str, vida: int, ataque: int, defensa: int):
        super().__init__(nombre, vida, ataque, defensa)

    def atacar(self, objetivo: Personaje):
        # Habilidad: Su ataque ignora la defensa del objetivo por completo.
        danio_final = self.ataque
        
        print(f"🚀 [Mago] {self.nombre} dispara un rayo repulsor que ignora la defensa de {objetivo.nombre}!")
        objetivo.recibir_danio(danio_final)


class Arquero(Personaje):
    def __init__(self, nombre: str, vida: int, ataque: int, defensa: int):
        super().__init__(nombre, vida, ataque, defensa)

    def atacar(self, objetivo: Personaje):
        # Habilidad: Si su ataque es mayor que la defensa del objetivo, hace el doble de daño.
        if self.ataque > objetivo.defensa:
            danio_base = self.ataque * 2
            print(f"🏹 [Arquero] {self.nombre} encuentra una debilidad! ¡Daño DUPLICADO!")
        else:
            danio_base = self.ataque
            print(f"🏹 [Arquero] {self.nombre} dispara una flecha estándar.")
            
        danio_final = max(1, danio_base - objetivo.defensa)
        objetivo.recibir_danio(danio_final)


#  SISTEMA DE COMBATE (Ciclo por turnos) 

def iniciar_combate(p1: Personaje, p2: Personaje):
    print("=" * 60)
    print(f"   ⚔️ ¡COMIENZA EL DUELO DE GUARDIANES! ⚔️")
    print(f"   {p1.nombre} vs {p2.nombre}")
    print("=" * 60)
    
    turno = 1
    # El juego continúa hasta que la vida de uno llegue a 0
    while p1.vida > 0 and p2.vida > 0:
        print(f"\n--- Turno {turno} ---")
        
        # Atacante y Defensor de este turno
        atacante, defensor = p1, p2
        
        # Realizar el ataque del jugador actual
        atacante.atacar(defensor)
        
        # Verificar si el defensor fue derrotado
        if defensor.vida <= 0:
            print(f"\n💀 {defensor.nombre} ha caído en combate.")
            print(f"🏆 ¡{atacante.nombre} es el vencedor de la batalla! 🏆")
            break
            
        # Alternar turnos para el siguiente ciclo
        p1, p2 = p2, p1
        turno += 1


# EJECUCIÓN DEL JUEGO 
if __name__ == "__main__":
    #  Instanciar Clases Concretas con los nuevos nombres
    # Thor como Guerrero (Vida: 100, Ataque: 30, Defensa: 20)
    thor = Guerrero(nombre="Thor, el Dios del Trueno", vida=100, ataque=30, defensa=20)
    
    # Iron Man como Mago (Vida: 80, Ataque: 40, Defensa: 10)
    iron_man = Mago(nombre="Iron Man", vida=80, ataque=40, defensa=10)
    
    # Iniciar simulación de batalla
    iniciar_combate(thor, iron_man)
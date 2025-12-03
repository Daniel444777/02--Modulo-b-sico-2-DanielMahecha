# ----------------------------------------------------------------------
# PASO 1: Clase Básica (El Molde)
# ----------------------------------------------------------------------

# Creamos la clase Perro. Por ahora, solo es una definición.
class Perro:
    # Usamos pass porque la clase está vacía (no tiene atributos ni métodos aún)
    pass

# Creamos objetos (Instancias) a partir del molde Perro
mi_perro = Perro()
tu_perro = Perro()

# Imprimimos para verificar que se crearon los objetos
print("Mi objeto perro:", mi_perro)
print("Tu objeto perro:", tu_perro)
# Observa que son objetos diferentes en memoria

# MINI-TAREA (Pág. 5): Clase Casa
class Casa:
    pass
# ----------------------------------------------------------------------
# ----------------------------------------------------------------------
# PASO 2: Clase con Atributos y Métodos (Ejercicio Guiado: Automóvil)
# ----------------------------------------------------------------------

class Automovil:
    # Constructor: Define el estado inicial (atributos)
    def __init__(self, marca, modelo, anio):
        self.marca = marca      # Atributo público
        self.modelo = modelo    # Atributo público
        self.anio = anio        # Atributo público
        self.velocidad = 0      # Atributo inicial

    # Método 1: Comportamiento - Acelerar
    def acelerar(self, incremento):
        self.velocidad += incremento
        print(f"El {self.modelo} está acelerando. Velocidad actual: {self.velocidad} km/h.")

    # Método 2: Comportamiento - Mostrar Información
    def mostrar_info(self):
        return f"Auto: {self.marca} {self.modelo} ({self.anio})"

# 1. Crear un objeto (Instanciar)
mi_coche = Automovil("Tesla", "Model 3", 2023)
otro_coche = Automovil("Toyota", "Corolla", 2020)

# 2. Acceder a atributos
print("\n--- PASO 2: Automóvil ---")
print(f"Mi coche es un {mi_coche.marca}.") # Tesla
print(otro_coche.mostrar_info()) # Auto: Toyota Corolla (2020)

# 3. Llamar a métodos (Ejecutar comportamiento)
mi_coche.acelerar(50)
mi_coche.acelerar(30)
# ----------------------------------------------------------------------
# ----------------------------------------------------------------------
# PASO 3: Encapsulación (Clase Persona)
# ----------------------------------------------------------------------

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        # Atributo "privado" (convención)
        self.__edad = edad 

    # @property: Permite leer el atributo privado como si fuera público (persona.edad)
    @property
    def edad(self):
        return self.__edad

    # @setter: Permite modificar el atributo privado, pero CON VALIDACIÓN
    @edad.setter
    def edad(self, nueva_edad):
        if nueva_edad > 0:
            self.__edad = nueva_edad
        else:
            print("Error: La edad debe ser un número positivo.")
            
# Creamos la persona
p1 = Persona("Ana", 30)

print("\n--- PASO 3: Encapsulación ---")
print(f"Edad inicial (lectura con property): {p1.edad}") # 30

# Intentamos modificar la edad (se usa el setter)
p1.edad = 35 
print(f"Nueva edad: {p1.edad}") # 35

# Intentamos modificar con un valor inválido (la validación actúa)
p1.edad = -5 
print(f"Edad después de error: {p1.edad}") # Sigue siendo 35
# ----------------------------------------------------------------------
# ----------------------------------------------------------------------
# PASO 4: Herencia (Clase Padre y Clase Hija)
# ----------------------------------------------------------------------

# Clase Padre
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre
        
    def comer(self):
        print(f"{self.nombre} está comiendo.")

# Clase Hija: Hereda de Animal (se indica entre paréntesis)
class Gato(Animal):
    def __init__(self, nombre, raza):
        # Llamamos al constructor de la clase padre
        super().__init__(nombre)
        self.raza = raza

    # Nuevo método específico de Gato
    def maullar(self):
        print(f"{self.nombre} ({self.raza}) dice ¡Miau!")
        
# 1. Creamos un objeto Gato
gato_michi = Gato("Michi", "Siamés")

print("\n--- PASO 4: Herencia ---")
# 2. El gato usa un método de la Clase Padre (Animal)
gato_michi.comer() # Michi está comiendo.

# 3. El gato usa un método propio
gato_michi.maullar() # Michi (Siamés) dice ¡Miau!
# ----------------------------------------------------------------------
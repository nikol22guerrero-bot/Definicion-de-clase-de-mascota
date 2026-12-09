class Mascota:
    # Método constructor
    def __init__(self, nombre, especie, edad):
        # 🔹 3 atributos como mínimo
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # 🔹 Método 1: Presentar información de la mascota
    def presentar(self):
        return f"Hola, me llamo {self.nombre}, soy un/a {self.especie} y tengo {self.edad} años."

    # 🔹 Método 2: Cumplir años
    def cumplir_anios(self):
        self.edad += 1
        return f"¡{self.nombre} ha cumplido años! Ahora tiene {self.edad} años."


mascota1 = Mascota("Luna", "gata", 3)
mascota2 = Mascota("Rocky", "perro", 5)

print("=== Información de las mascotas ===")
print(mascota1.presentar())
print(mascota2.presentar())
print()

print("=== ¡Cumpleaños! ===")
print(mascota1.cumplir_anios())
print(mascota2.cumplir_anios())
print()

print("=== Información actualizada ===")
print(mascota1.presentar())
print(mascota2.presentar())

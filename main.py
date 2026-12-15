def saludar(nombre):
    return f"¡Hola, {nombre}! Bienvenido a Python con GitHub Copilot."


def calcular_promedio(numeros: list[float]) -> float:
    """Calcula el promedio de una lista de números.

    Ejemplos:
        >>> calcular_promedio([10, 20, 30])
        20.0
        >>> calcular_promedio([4.5, 5.5])
        5.0
    """
    if not numeros:
        raise ValueError("La lista no puede estar vacía.")

    return sum(numeros) / len(numeros)


mensaje = saludar("Enrique")
print(mensaje)

print(calcular_promedio([10, 20, 30]))
print(calcular_promedio([4.5, 5.5]))

try:
    calcular_promedio([])
except ValueError as error:
    print(error)
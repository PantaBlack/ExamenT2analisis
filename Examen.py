import random

def aleatorios():
    return ''.join(chr(random.randint(97, 122)) for _ in range(4))

def listas(n):
    return [[aleatorios() for _ in range(n)] for _ in range(n)]

def objetos(palabra):
    vocales = 'aeiou'
    return any(vocal in palabra for vocal in vocales)

def repetitivos(matriz):
    if len(matriz) == 1:
        return sum(1 for palabra in matriz[0] if objetos(palabra))
    mid = len(matriz) // 2
    submatriz1 = [fila[:mid] for fila in matriz[:mid]]
    submatriz2 = [fila[mid:] for fila in matriz[:mid]]
    submatriz3 = [fila[:mid] for fila in matriz[mid:]]
    submatriz4 = [fila[mid:] for fila in matriz[mid:]]
    return (repetitivos(submatriz1) +
            repetitivos(submatriz2) +
            repetitivos(submatriz3) +
            repetitivos(submatriz4))

def mostrar(matriz):
    for fila in matriz:
        print(' '.join(fila))

tamano_matriz = 8
matriz = listas(tamano_matriz)

print("Matriz generada:")
mostrar(matriz)
resultado = repetitivos(matriz)
print(f"Cantidad de palabras con al menos una vocal: {resultado}")

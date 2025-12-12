# Crea un programa que de acuerdo a una lista de palabras, solo imprima las que tengan más de 8 caracteres de longitud.

# Lista de palabras:
palabras = ["desafiante", "programación", "algoritmo", "python", "computadora"]

# Filtrar e imprimir palabras con más de 8 caracteres
for palabra in palabras:
    if len(palabra) > 8:
        print(f"Palabra '{palabra}' tiene longitud superior a 8 caracteres.")

# Salida esperada:
# Palabra 'desafiante' tiene longitud superior a 8 caracteres.
# Palabra 'programación' tiene longitud superior a 8 caracteres.
# Palabra 'computadora' tiene longitud superior a 8 caracteres.

# Reto: Funciones Incorporadas de Python

## Descripción
Este programa demuestra el uso de la función incorporada `len()` de Python para filtrar palabras según su longitud.

## Objetivo
Crear un programa que filtre una lista de palabras e imprima únicamente aquellas que tengan más de 8 caracteres de longitud.

## Funcionalidad
- Utiliza una lista predefinida de palabras relacionadas con programación
- Aplica la función `len()` para determinar la longitud de cada palabra
- Filtra e imprime las palabras que cumplen el criterio (> 8 caracteres)

## Palabras de prueba
- "desafiante" (10 caracteres) ✅
- "programación" (12 caracteres) ✅
- "algoritmo" (9 caracteres) ✅
- "python" (6 caracteres) ❌
- "computadora" (11 caracteres) ✅

## Ejecución
```bash
python reto-funciones-incorporadas.py
```

## Salida esperada
```
Palabra 'desafiante' tiene longitud superior a 8 caracteres.
Palabra 'programación' tiene longitud superior a 8 caracteres.
Palabra 'algoritmo' tiene longitud superior a 8 caracteres.
Palabra 'computadora' tiene longitud superior a 8 caracteres.
```

## Conceptos de Python utilizados
- Función incorporada `len()`
- Bucles `for`
- Condicionales `if`
- Formateo de strings con f-strings
- Listas
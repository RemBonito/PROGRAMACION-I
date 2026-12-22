# Programación I

Ejercicios en Python sobre las estructuras básicas de programación: secuenciales, condicionales y repetitivas.

## Contenido

| Archivo | Tema | Qué incluye |
|---|---|---|
| `Estructuras_Secuenciales.py` | Entrada, proceso y salida | 10 ejercicios |
| `Estructuras_Condicionales.py` | `if`, `elif`, `else` | 10 ejercicios |
| `Estructuras_Repetitivas.py` | `while` y `for` | Juego de combate por turnos |

### Estructuras secuenciales

1. Hola Mundo
2. Saludo personalizado
3. Presentación con datos personales
4. Área y perímetro de un círculo
5. Conversión de segundos a horas
6. Tabla de multiplicar
7. Suma, resta, multiplicación y división de dos números
8. Índice de masa corporal (IMC)
9. Conversión de Celsius a Fahrenheit
10. Promedio de tres números

### Estructuras condicionales

1. Mayoría de edad
2. Nota aprobada o desaprobada
3. Verificación de número par
4. Clasificación por grupo de edad
5. Validación del largo de una contraseña (8 a 14 caracteres)
6. Sesgo de una lista aleatoria según moda, mediana y media
7. Agregado de `!` a frases terminadas en vocal
8. Formato de un nombre (mayúsculas, minúsculas o título)
9. Clasificación de la magnitud de un terremoto
10. Estación del año según hemisferio y fecha

### Estructuras repetitivas: la arena

Un combate por consola entre un gladiador (el jugador) y un enemigo. Ambos empiezan con 100 puntos de vida.

| Acción | Efecto |
|---|---|
| 1. Ataque Pesado | 15 de daño, o 22.5 si el enemigo tiene menos de 20 de vida |
| 2. Ráfaga Veloz | Hasta 3 golpes de 5 de daño |
| 3. Curar | Recupera 30 de vida (máximo 100). Hay 3 pociones |

Después de cada turno, si el enemigo sigue en pie, ataca y quita 12 puntos de vida. Gana quien deje al otro sin vida.

## Requisitos

- Python 3.8 o superior
- No necesita librerías externas

## Cómo ejecutar

Desde la carpeta del repositorio:

```bash
python Estructuras_Secuenciales.py
python Estructuras_Condicionales.py
python Estructuras_Repetitivas.py
```

En los archivos secuencial y condicional, los ejercicios se ejecutan uno detrás de otro, en orden. En algunos sistemas el comando es `python3` en lugar de `python`.

# Tarea 4 — Optimizador con Algoritmo Genético

Programa en Python que encuentra el valor óptimo de una función usando un algoritmo genético. Soporta funciones de una o más variables, permite guardar y cargar poblaciones, y admite funciones personalizadas definidas en archivos externos.

---

## Requisitos

- Python 3.8 o superior
- NumPy

```bash
pip install numpy
```

---

## Archivos incluidos

```
.
├── main.py                # Programa principal interactivo
├── genetic_algorithm.py   # Implementación del algoritmo genético
├── function_a.py          # Función a: y = sin²(x) / x
├── function_b.py          # Función b: z = 20 + x − 10·cos(2πx) + y − 10·cos(2πy)
├── train_populations.py   # Script para regenerar las 4 poblaciones entrenadas
├── pop_a_low.json         # Población entrenada: función a, mutación baja (0.2)
├── pop_a_high.json        # Población entrenada: función a, mutación alta (2.5)
├── pop_b_low.json         # Población entrenada: función b, mutación baja (0.5)
└── pop_b_high.json        # Población entrenada: función b, mutación alta (2.5)
```

---

## Cómo ejecutar

```bash
python3 main.py
```

El programa es completamente interactivo. A continuación se describe cada paso.

---

## Guía de uso paso a paso

### 1. Seleccionar la función a optimizar

Al iniciar, el programa muestra tres opciones:

```
Seleccione la función a optimizar:
  1. Función a: y = sin²(x) / x
  2. Función b: z = 20 + x - 10·cos(2πx) + y - 10·cos(2πy)
  3. Función personalizada (archivo .py)
```

Ingrese `1`, `2` o `3`. Si elige la opción 3, se le pedirá la ruta al archivo `.py` de la función (ver sección [Funciones personalizadas](#funciones-personalizadas)).

---

### 2. Cargar una población existente o crear una nueva

```
¿Cargar población desde archivo? (s/n):
```

#### Opción A — Cargar desde archivo

Ingrese `s`. El programa muestra un submenú con las 4 poblaciones incluidas en el proyecto y una quinta opción para cargar cualquier otro archivo:

```
Seleccione la población a cargar:
  1. pop_a_low.json  — Función a, mutación baja  (0.2)
  2. pop_a_high.json — Función a, mutación alta  (2.5)
  3. pop_b_low.json  — Función b, mutación baja  (0.5)
  4. pop_b_high.json — Función b, mutación alta  (2.5)
  5. Otro archivo (ingresar ruta)
```

Tras seleccionar, el programa muestra todos los parámetros y los miembros de la población ordenados de mejor a peor. Luego pregunta si desea continuar entrenando desde donde se dejó.

> **Importante:** seleccione la misma función con la que fue entrenada la población. Si las dimensiones no coinciden (por ejemplo, cargar `pop_b_low.json` con la función a seleccionada), el programa mostrará un error y no cargará el archivo.
>
> Si la población ya completó su límite de generaciones, el programa lo advertirá y mostrará los resultados sin ejecutar más iteraciones.

#### Opción B — Crear una nueva población

Ingrese `n`. El programa solicita cuatro parámetros (presione Enter para aceptar el valor por defecto):

| Parámetro | Descripción | Valor por defecto | Mínimo |
|---|---|---|---|
| Tamaño de población | Número de individuos | 10 | 1 (recomendado ≥ 3) |
| Umbral de diferencia | Criterio de convergencia (diferencia entre mejor y peor fitness) | 0.05 | — |
| Generaciones máximas | Límite de iteraciones | 500 | 1 |
| Variabilidad de mutación | Desviación estándar de la mutación gaussiana | 1.0 | — |

```
Tamaño de población (default 10):
Umbral de diferencia (default 0.05):
Generaciones máximas (default 500):
Variabilidad de mutación (default 1):
```

---

### 3. Evolución de la población

Durante el entrenamiento, el programa imprime al final de cada generación el número de la misma junto con los valores **máximo**, **mediana** y **mínimo** del fitness en la población:

```
Gen    1: Max=0.724570  Median=0.615681  Min=-0.670437
Gen    2: Max=0.724570  Median=0.705818  Min=0.102949
Gen    3: Max=0.724570  Median=0.723860  Min=0.528280
Gen    4: Max=0.724611  Median=0.724565  Min=0.723777

Convergencia alcanzada en generación 4.
```

El ciclo termina cuando se alcanza el número máximo de generaciones **o** cuando la diferencia entre el mejor y peor fitness cae por debajo del umbral configurado.

---

### 4. Resultados finales

Al terminar el entrenamiento (o al cargar una población), el programa muestra:

- Todos los parámetros de la corrida
- Todos los miembros de la población ordenados de mejor a peor, con sus genes y valor de fitness

```
=================================================================
RESULTADOS FINALES
=================================================================
  Tamaño de población   : 20
  Umbral de diferencia  : 0.001
  Generaciones transcurridas: 4
  Variabilidad de mutación  : 0.2

  Población (mejor a peor):
    1.  [  1.164891]  → fitness:     0.724611
    2.  [  1.164848]  → fitness:     0.724611
    ...
=================================================================
```

---

### 5. Guardar la población

```
¿Guardar población? (s/n):
Nombre del archivo (ej. poblacion.json):
```

El archivo JSON guarda todos los parámetros y genes de cada individuo, y puede cargarse en sesiones posteriores.

---

## Funciones personalizadas

Para usar una función propia, cree un archivo `.py` con la siguiente estructura:

```python
import numpy as np

BOUNDS = [(-10.0, 10.0)]   # Un par (mín, máx) por cada dimensión
DIMENSIONS = 1             # Número de variables
NAME = "mi función"        # Nombre descriptivo (opcional)

def fitness(individual):
    x = individual[0]
    return -x**2 + 5       # Retorna el valor a MAXIMIZAR
```

Para funciones de dos variables:

```python
import numpy as np

BOUNDS = [(-5.0, 5.0), (-5.0, 5.0)]
DIMENSIONS = 2
NAME = "f(x, y) = -(x² + y²)"

def fitness(individual):
    x, y = individual[0], individual[1]
    return -(x**2 + y**2)
```

Reglas que debe cumplir el archivo:
- Definir `BOUNDS` como lista de tuplas `(mínimo, máximo)`, una por variable. **Obligatorio.**
- Definir una función `fitness(individual)` que reciba una lista de floats y retorne un número. **Obligatorio. El algoritmo maximiza este valor.**
- El archivo puede importar cualquier librería estándar o de terceros.

El programa valida la presencia de `BOUNDS` y `fitness` al cargar el archivo y muestra un error descriptivo si alguno falta.

---

## Poblaciones entrenadas incluidas

Las siguientes poblaciones ya están listas para cargar. Demuestran el efecto de la variabilidad de mutación sobre la distribución final de la población.

### Función a — `y = sin²(x) / x`, `x ∈ [−10, 10]`

| Archivo | Mutación | Generaciones | Mejor x | Mejor fitness |
|---|---|---|---|---|
| `pop_a_low.json` | 0.2 (baja) | 4 | ≈ 1.1649 | ≈ 0.7246 |
| `pop_a_high.json` | 2.5 (alta) | 77 | ≈ 1.1656 | ≈ 0.7246 |

Con mutación baja la población converge en pocas generaciones formando un cluster compacto alrededor del óptimo. Con mutación alta el algoritmo explora más ampliamente pero igualmente llega al óptimo global.

### Función b — `z = 20 + x − 10·cos(2πx) + y − 10·cos(2πy)`, `x, y ∈ [−10, 10]`

| Archivo | Mutación | Generaciones | Mejor (x, y) | Mejor fitness |
|---|---|---|---|---|
| `pop_b_low.json` | 0.5 (baja) | 2000 | ≈ (9.50, 9.50) | ≈ 59.00 |
| `pop_b_high.json` | 2.5 (alta) | 1000 | ≈ (9.50, 9.50) | ≈ 59.00 |

Esta función tiene múltiples óptimos locales. Con mutación baja la población tarda más en escapar de mínimos locales y converge lentamente; con mutación alta explora más ampliamente y la población mantiene mayor dispersión a lo largo del entrenamiento.

---

## Regenerar las poblaciones

Para volver a entrenar las 4 poblaciones desde cero:

```bash
python3 train_populations.py
```

Este script es no interactivo y sobrescribe los cuatro archivos JSON.

---

## Detalles del algoritmo

| Componente | Implementación |
|---|---|
| Inicialización | Distribución uniforme dentro de los límites de cada variable |
| Selección | Torneo de tamaño 3 (se reduce automáticamente si la población es menor) |
| Cruce | BLX-0.5 (blend crossover): permite explorar ligeramente fuera del rango de los padres |
| Mutación | Gaussiana con desviación estándar = variabilidad de mutación; probabilidad 20 % por gen |
| Elitismo | El mejor individuo de cada generación pasa sin cambios a la siguiente |
| Convergencia | Se detiene cuando `max(fitness) − min(fitness) < umbral` |

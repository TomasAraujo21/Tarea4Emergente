"""
Genetic Algorithm Optimizer — Tarea 4
"""

import importlib.util
import os
import sys

from genetic_algorithm import GeneticAlgorithm

# Resolve script directory robustly regardless of how main.py is invoked
_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


def load_function_module(path):
    path = os.path.abspath(path)
    spec = importlib.util.spec_from_file_location("function_module", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def prompt(msg, default=None):
    raw = input(msg).strip()
    if raw == "" and default is not None:
        return default
    return raw


def main():
    print("=" * 55)
    print("   Optimizador con Algoritmo Genético — Tarea 4")
    print("=" * 55)

    # --- Select function ---
    print("\nSeleccione la función a optimizar:")
    print("  1. Función a: y = sin²(x) / x")
    print("  2. Función b: z = 20 + x - 10·cos(2πx) + y - 10·cos(2πy)")
    print("  3. Función personalizada (archivo .py)")

    choice = prompt("Opción (1/2/3): ")

    if choice == "1":
        func_file = os.path.join(_SCRIPT_DIR, "function_a.py")
    elif choice == "2":
        func_file = os.path.join(_SCRIPT_DIR, "function_b.py")
    elif choice == "3":
        func_file = prompt("Ruta del archivo de función: ")
    else:
        print("Opción inválida.")
        sys.exit(1)

    if not os.path.exists(func_file):
        print(f"Error: archivo no encontrado: {func_file}")
        sys.exit(1)

    module = load_function_module(func_file)

    # Validate that the module exposes the required interface
    if not hasattr(module, "fitness") or not callable(module.fitness):
        print("Error: el archivo de función debe definir una función llamada 'fitness'.")
        sys.exit(1)
    if not hasattr(module, "BOUNDS"):
        print("Error: el archivo de función debe definir una variable 'BOUNDS'.")
        sys.exit(1)

    print(f"\nFunción cargada: {getattr(module, 'NAME', func_file)}")

    # --- Load or create population ---
    load_choice = prompt("\n¿Cargar población desde archivo? (s/n): ").lower()

    if load_choice == "s":
        print("\nSeleccione la población a cargar:")
        print("  1. pop_a_low.json  — Función a, mutación baja  (0.2)")
        print("  2. pop_a_high.json — Función a, mutación alta  (2.5)")
        print("  3. pop_b_low.json  — Función b, mutación baja  (0.5)")
        print("  4. pop_b_high.json — Función b, mutación alta  (2.5)")
        print("  5. Otro archivo (ingresar ruta)")

        _PRELOADED = {
            "1": os.path.join(_SCRIPT_DIR, "pop_a_low.json"),
            "2": os.path.join(_SCRIPT_DIR, "pop_a_high.json"),
            "3": os.path.join(_SCRIPT_DIR, "pop_b_low.json"),
            "4": os.path.join(_SCRIPT_DIR, "pop_b_high.json"),
        }
        pop_choice = prompt("Opción (1-5): ")
        if pop_choice in _PRELOADED:
            filename = _PRELOADED[pop_choice]
        elif pop_choice == "5":
            filename = prompt("Ruta del archivo JSON: ")
        else:
            print("Opción inválida.")
            sys.exit(1)

        ga = GeneticAlgorithm(module.fitness, module.BOUNDS)
        try:
            ga.load_population(filename)
        except FileNotFoundError:
            print(f"Error: no se encontró el archivo '{filename}'.")
            sys.exit(1)
        except (ValueError, KeyError) as exc:
            print(f"Error al cargar la población: {exc}")
            sys.exit(1)

        print(f"Población cargada desde '{filename}'.")
        ga.display_results()

        cont = prompt("\n¿Continuar entrenando? (s/n): ").lower()
        if cont == "s":
            ga.run()
    else:
        pop_size_raw = prompt("Tamaño de población (default 10): ", 10)
        pop_size = int(pop_size_raw)
        if pop_size < 1:
            print("Error: el tamaño de población debe ser al menos 1.")
            sys.exit(1)
        if pop_size < 3:
            print("Advertencia: se recomienda un tamaño de población de al menos 3 "
                  "para que la selección por torneo sea efectiva.")

        threshold = float(prompt("Umbral de diferencia (default 0.05): ", 0.05))
        max_gen_raw = prompt("Generaciones máximas (default 500): ", 500)
        max_gen = int(max_gen_raw)
        if max_gen < 1:
            print("Error: el número de generaciones debe ser al menos 1.")
            sys.exit(1)
        mutation = float(prompt("Variabilidad de mutación (default 1): ", 1.0))

        ga = GeneticAlgorithm(
            module.fitness,
            module.BOUNDS,
            pop_size=pop_size,
            threshold=threshold,
            max_generations=max_gen,
            mutation_variability=mutation,
        )
        ga.create_population()
        ga.run()

    # --- Optionally save ---
    save_choice = prompt("\n¿Guardar población? (s/n): ").lower()
    if save_choice == "s":
        filename = prompt("Nombre del archivo (ej. poblacion.json): ")
        ga.save_population(filename)
        print(f"Población guardada en '{filename}'.")


if __name__ == "__main__":
    main()

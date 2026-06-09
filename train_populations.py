"""
Script no interactivo para generar las 4 poblaciones requeridas.
Ejecutar: python train_populations.py
"""

import os

import function_a
import function_b
from genetic_algorithm import GeneticAlgorithm

CONFIGS = [
    {
        "module": function_a,
        "mutation": 0.2,
        "label": "función a — mutación BAJA (0.2)",
        "filename": "pop_a_low.json",
        "pop_size": 20,
        "max_gen": 1000,
    },
    {
        "module": function_a,
        "mutation": 2.5,
        "label": "función a — mutación ALTA (2.5)",
        "filename": "pop_a_high.json",
        "pop_size": 20,
        "max_gen": 1000,
    },
    {
        "module": function_b,
        "mutation": 0.5,
        "label": "función b — mutación BAJA (0.5)",
        "filename": "pop_b_low.json",
        "pop_size": 30,
        "max_gen": 2000,
    },
    {
        "module": function_b,
        "mutation": 2.5,
        "label": "función b — mutación ALTA (2.5)",
        "filename": "pop_b_high.json",
        "pop_size": 30,
        "max_gen": 2000,
    },
]

THRESHOLD = 0.001


def train(config):
    mod = config["module"]
    ga = GeneticAlgorithm(
        fitness_func=mod.fitness,
        bounds=mod.BOUNDS,
        pop_size=config["pop_size"],
        threshold=THRESHOLD,
        max_generations=config["max_gen"],
        mutation_variability=config["mutation"],
    )
    ga.create_population()
    ga.run()
    outpath = os.path.join(os.path.dirname(__file__), config["filename"])
    ga.save_population(outpath)
    print(f"\nGuardado: {outpath}\n{'='*65}\n")


if __name__ == "__main__":
    for cfg in CONFIGS:
        print(f"\n{'#'*65}")
        print(f"  Entrenando: {cfg['label']}")
        print(f"{'#'*65}\n")
        train(cfg)

    print("Todas las poblaciones han sido generadas.")

import json
import statistics
import numpy as np


class GeneticAlgorithm:
    def __init__(self, fitness_func, bounds, pop_size=10, threshold=0.05,
                 max_generations=500, mutation_variability=1.0):
        self.fitness_func = fitness_func
        self.bounds = bounds
        self.pop_size = pop_size
        self.threshold = threshold
        self.max_generations = max_generations
        self.mutation_variability = mutation_variability
        self.population = []
        self.current_generation = 0

    # ------------------------------------------------------------------
    # Population management
    # ------------------------------------------------------------------

    def create_population(self):
        self.population = []
        for _ in range(self.pop_size):
            genes = [np.random.uniform(lo, hi) for lo, hi in self.bounds]
            self.population.append({"genes": genes, "fitness": self.fitness_func(genes)})
        self.current_generation = 0

    def save_population(self, filename):
        data = {
            "pop_size": self.pop_size,
            "threshold": self.threshold,
            "max_generations": self.max_generations,
            "mutation_variability": self.mutation_variability,
            "current_generation": self.current_generation,
            "population": self.population,
        }
        with open(filename, "w") as f:
            json.dump(data, f, indent=2)

    def load_population(self, filename):
        with open(filename, "r") as f:
            data = json.load(f)

        # Validate gene dimensionality before accepting the file
        individuals = data.get("population", [])
        if individuals:
            loaded_dims = len(individuals[0]["genes"])
            expected_dims = len(self.bounds)
            if loaded_dims != expected_dims:
                raise ValueError(
                    f"El archivo contiene individuos de {loaded_dims} dimensión(es) "
                    f"pero la función activa requiere {expected_dims}. "
                    "Cargue el archivo con la función correcta seleccionada."
                )

        self.pop_size = data["pop_size"]
        self.threshold = data["threshold"]
        self.max_generations = data["max_generations"]
        self.mutation_variability = data["mutation_variability"]
        self.current_generation = data["current_generation"]
        self.population = individuals
        for ind in self.population:
            ind["fitness"] = self.fitness_func(ind["genes"])

    # ------------------------------------------------------------------
    # Genetic operators
    # ------------------------------------------------------------------

    def _tournament_select(self, k=3):
        # Degrade gracefully when population is smaller than tournament size
        k = min(k, len(self.population))
        idx = np.random.choice(len(self.population), size=k, replace=False)
        best = max(idx, key=lambda i: self.population[i]["fitness"])
        return self.population[best]

    def _crossover(self, p1, p2):
        # BLX-0.5: blend crossover — allows offspring slightly outside parents' range
        alpha = 0.5
        child_genes = []
        for g1, g2, (lo, hi) in zip(p1["genes"], p2["genes"], self.bounds):
            lo_blend = min(g1, g2) - alpha * abs(g1 - g2)
            hi_blend = max(g1, g2) + alpha * abs(g1 - g2)
            gene = np.random.uniform(lo_blend, hi_blend)
            child_genes.append(float(np.clip(gene, lo, hi)))
        return child_genes

    def _mutate(self, genes):
        mutated = []
        for gene, (lo, hi) in zip(genes, self.bounds):
            if np.random.random() < 0.2:
                gene = gene + np.random.normal(0, self.mutation_variability)
                gene = float(np.clip(gene, lo, hi))
            mutated.append(gene)
        return mutated

    # ------------------------------------------------------------------
    # Main loop
    # ------------------------------------------------------------------

    def _evolve_one_generation(self):
        # O(n) max instead of O(n log n) sort — elitism only needs the single best
        best_ind = max(self.population, key=lambda x: x["fitness"])
        new_pop = [best_ind]

        while len(new_pop) < self.pop_size:
            p1 = self._tournament_select()
            p2 = self._tournament_select()
            genes = self._crossover(p1, p2)
            genes = self._mutate(genes)
            new_pop.append({"genes": genes, "fitness": self.fitness_func(genes)})

        self.population = new_pop
        self.current_generation += 1

    def _converged(self, fits):
        return (max(fits) - min(fits)) < self.threshold

    def run(self):
        remaining = self.max_generations - self.current_generation
        if remaining <= 0:
            print(
                f"Advertencia: la población ya completó el máximo de generaciones "
                f"({self.current_generation}/{self.max_generations}). "
                "No se ejecutarán más generaciones."
            )
            self.display_results()
            return

        for _ in range(remaining):
            self._evolve_one_generation()
            fits = [ind["fitness"] for ind in self.population]
            best = max(fits)
            med = statistics.median(fits)
            worst = min(fits)
            print(
                f"Gen {self.current_generation:4d}: "
                f"Max={best:.6f}  Median={med:.6f}  Min={worst:.6f}"
            )
            if self._converged(fits):
                print(f"\nConvergencia alcanzada en generación {self.current_generation}.")
                break
        self.display_results()

    # ------------------------------------------------------------------
    # Display
    # ------------------------------------------------------------------

    def display_results(self):
        print("\n" + "=" * 65)
        print("RESULTADOS FINALES")
        print("=" * 65)
        print(f"  Tamaño de población   : {self.pop_size}")
        print(f"  Umbral de diferencia  : {self.threshold}")
        print(f"  Generaciones transcurridas: {self.current_generation}")
        print(f"  Variabilidad de mutación  : {self.mutation_variability}")
        print("\n  Población (mejor a peor):")
        sorted_pop = sorted(self.population, key=lambda x: x["fitness"], reverse=True)
        for rank, ind in enumerate(sorted_pop, 1):
            genes_str = "  ".join(f"{g:10.6f}" for g in ind["genes"])
            print(f"  {rank:3d}.  [{genes_str}]  → fitness: {ind['fitness']:12.6f}")
        print("=" * 65)

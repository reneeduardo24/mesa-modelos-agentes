# Exploración y modificación de modelos clásicos en Mesa

## 1. Objetivo de la asignación

La asignación consiste en explorar modelos basados en agentes usando Mesa en Python. Se deben seleccionar al menos dos modelos clásicos de la biblioteca de Mesa, modificar su código fuente para introducir nuevas variables o reglas, ejecutar el modelo original y el modificado, comparar resultados y explicar técnicamente cómo los cambios a nivel micro alteran el comportamiento emergente a nivel macro.

Este proyecto cumple los requisitos principales: uso de Mesa en Python, selección de dos modelos clásicos, modificación directa de código fuente, introducción de nuevas variables, comparación entre versión original y modificada, análisis del comportamiento emergente, visualizaciones con Solara y explicación técnica de los cambios.

## 2. Plataforma utilizada: Mesa en Python

Mesa es una biblioteca de Python para construir, ejecutar, visualizar y analizar modelos basados en agentes. Permite definir agentes, espacios, reglas de interacción, recolección de datos y visualizaciones. En este proyecto se conservaron los ejemplos oficiales de Mesa y se hicieron cambios mínimos para introducir nuevas reglas micro y observar efectos macro.

## 3. Modelos seleccionados

### 3.1 Wolf-Sheep Predation

Wolf-Sheep Predation representa un sistema ecológico depredador-presa. Sus agentes son ovejas, lobos y parches de pasto. Las ovejas se mueven, comen pasto, ganan energía y se reproducen. Los lobos se mueven, comen ovejas, ganan energía y se reproducen. El pasto actúa como recurso renovable.

El comportamiento emergente principal es la dinámica poblacional entre depredadores, presas y recursos. El modelo es adecuado porque permite observar oscilaciones, posibles extinciones y cambios espaciales a partir de reglas locales simples.

### 3.2 Schelling Segregation

Schelling Segregation representa segregación espacial emergente. Los agentes pertenecen a grupos y evalúan si están satisfechos según la proporción de vecinos similares. Si no están satisfechos, pueden moverse a otra celda.

El comportamiento emergente principal es la formación de agrupamientos o segregación espacial. El modelo es adecuado porque conecta claramente reglas individuales de preferencia local con patrones globales de distribución espacial.

## 4. Estado original de los modelos

Wolf-Sheep original:

- Ovejas se mueven, comen pasto, ganan energía y se reproducen.
- Lobos se mueven, comen ovejas, ganan energía y se reproducen.
- El pasto regenera con un tiempo fijo.
- La caza del lobo era automática si encontraba oveja.
- Métricas originales: `Wolves`, `Sheep` y `Grass`.

Schelling original:

- Los agentes tienen tipo o grupo.
- Todos usan el mismo valor de homofilia.
- Se calcula felicidad según vecinos similares.
- Si un agente está infeliz, se mueve automáticamente.
- Métricas originales: `happy`, `pct_happy`, `population`, `minority_pct`.

## 5. Cambios implementados en Wolf-Sheep Predation

### 5.1 Fertilidad heterogénea del pasto

Se agregó la variable individual `fertility` y los parámetros `fertility_min` y `fertility_max`. Cada `GrassPatch` recibe una fertilidad propia. Esa fertilidad modifica el tiempo de regeneración: celdas más fértiles regeneran más rápido y celdas menos fértiles regeneran más lento.

Fragmento de `GrassPatch.__init__`:

```python
def __init__(self, model, countdown, grass_regrowth_time, cell, fertility=1.0):
    super().__init__(model)
    self.fully_grown = countdown == 0
    self.grass_regrowth_time = grass_regrowth_time
    self.fertility = fertility
    self.cell = cell
```

Fragmento de `GrassPatch.get_eaten`:

```python
self.fully_grown = False
regrowth_delay = max(1, round(self.grass_regrowth_time / self.fertility))
self.model.schedule_event(self.regrow, after=regrowth_delay)
```

Fragmento de `WolfSheepScenario`:

```python
hunt_success_prob: float = 0.75
fertility_min: float = 0.6
fertility_max: float = 1.4
```

Fragmento de creación de `GrassPatch`:

```python
fertility_low = max(0.01, min(scenario.fertility_min, scenario.fertility_max))
fertility_high = max(fertility_low, scenario.fertility_min, scenario.fertility_max)
fertility = self.random.uniform(fertility_low, fertility_high)
GrassPatch(self, countdown, scenario.grass_regrowth_time, cell, fertility=fertility)
```

Fragmento de sliders en `app.py`:

```python
"fertility_min": Slider("Minimum Grass Fertility", 0.6, 0.1, 2.0, 0.1),
"fertility_max": Slider("Maximum Grass Fertility", 1.4, 0.1, 2.0, 0.1),
```

Efecto micro: cada celda de pasto tiene una productividad distinta. Efecto macro esperado: pueden aparecer zonas con más recurso, lo que puede modificar la distribución de ovejas y la estabilidad del sistema.

### 5.2 Caza imperfecta del lobo

Se agregó `hunt_success_prob` y la métrica `successful_hunts` expuesta como `SuccessfulHunts`. La caza solo tiene éxito si `random < hunt_success_prob`. Si falla, la oveja no se elimina y el lobo no gana energía. Si tiene éxito, la oveja se elimina, el lobo gana energía y se incrementa el contador.

Fragmento de `Wolf.__init__`:

```python
def __init__(self, model, energy=8, p_reproduce=0.04,
             energy_from_food=4, cell=None, hunt_success_prob=1.0):
    super().__init__(model, energy, p_reproduce, energy_from_food, cell)
    self.hunt_success_prob = hunt_success_prob
```

Fragmento de `Wolf.spawn_offspring`:

```python
Wolf(self.model, self.energy, self.p_reproduce,
     self.energy_from_food, self.cell, self.hunt_success_prob)
```

Fragmento de `Wolf.feed`:

```python
sheep = [obj for obj in self.cell.agents if isinstance(obj, Sheep)]
if sheep and self.random.random() < self.hunt_success_prob:
    sheep_to_eat = self.random.choice(sheep)
    self.energy += self.energy_from_food
    sheep_to_eat.remove()
    self.model.successful_hunts += 1
```

Fragmento de `DataCollector`:

```python
model_reporters = {
    "Wolves": lambda m: len(m.agents_by_type[Wolf]),
    "Sheep": lambda m: len(m.agents_by_type[Sheep]),
    "SuccessfulHunts": "successful_hunts",
}
```

Fragmento de reset en `step`:

```python
def step(self):
    self.successful_hunts = 0
    self.agents_by_type[Sheep].shuffle_do("step")
    self.agents_by_type[Wolf].shuffle_do("step")
    self.datacollector.collect(self)
```

Fragmentos de slider y gráfica:

```python
"hunt_success_prob": Slider("Wolf Hunt Success Probability", 0.75, 0.0, 1.0, 0.05)
```

```python
{"Wolves": "tab:orange", "Sheep": "tab:cyan", "Grass": "tab:green", "SuccessfulHunts": "tab:red"}
```

Efecto micro: el lobo no siempre logra cazar. Efecto macro esperado: disminuye la presión depredadora efectiva y pueden cambiar las oscilaciones entre lobos y ovejas.

## 6. Cambios implementados en Schelling Segregation

### 6.1 Homofilia heterogénea por agente

Se agregaron `homophily_mean` y `homophily_std`. Cada agente recibe un valor individual de `homophily`, generado con una distribución normal y limitado entre `0.0` y `1.0`.

Fragmento de `SchellingScenario`:

```python
homophily_mean: float = 0.4
homophily_std: float = 0.1
mobility: float = 0.8
move_threshold: float = 0.0
```

Fragmento de creación de `agent_homophily`:

```python
agent_homophily = float(
    max(0.0, min(1.0, self.rng.normal(
        scenario.homophily_mean,
        max(0.0, scenario.homophily_std),
    )))
)
```

Fragmento de `SchellingAgent.__init__`:

```python
self.homophily = homophily
self.mobility = mobility
self.move_threshold = move_threshold
self.similarity_fraction = 0.0
self.unhappiness_gap = 0.0
```

Fragmento de `assign_state`:

```python
if self.similarity_fraction < self.homophily:
    self.happy = False
else:
    self.happy = True
    self.model.happy += 1
```

Fragmento de `DataCollector`:

```python
"mean_homophily": lambda m: (
    sum(agent.homophily for agent in m.agents) / len(m.agents)
    if len(m.agents) > 0 else 0
),
```

Fragmento de sliders:

```python
"homophily_mean": Slider("Mean Homophily", 0.4, 0.0, 1.0, 0.05),
"homophily_std": Slider("Homophily Std Dev", 0.1, 0.0, 0.5, 0.01),
```

Efecto micro: cada agente tiene una tolerancia individual. Efecto macro esperado: pueden aparecer patrones espaciales menos uniformes y zonas mixtas más persistentes.

### 6.2 Fricción de movilidad

Se agregaron `mobility`, `move_threshold`, `similarity_fraction` y `unhappiness_gap`. También se agregaron las métricas `moves_this_step`, `total_moves` y `mean_similarity`.

Fragmento de cálculo de similitud e insatisfacción:

```python
if (valid_neighbors := len(neighbors)) > 0:
    self.similarity_fraction = similar_neighbors / valid_neighbors
else:
    self.similarity_fraction = 0.0

self.unhappiness_gap = max(0.0, self.homophily - self.similarity_fraction)
```

Fragmento de movimiento con fricción:

```python
if (
    not self.happy
    and self.unhappiness_gap >= self.move_threshold
    and self.random.random() < self.mobility
):
    target_cell = self.model.grid.select_random_empty_cell()
    if target_cell is not None:
        self.cell = target_cell
        self.model.moves_this_step += 1
        self.model.total_moves += 1
```

Fragmento de contadores:

```python
self.moves_this_step = 0
self.total_moves = 0
```

Fragmento de reset en `step`:

```python
self.happy = 0
self.moves_this_step = 0
self.agents.shuffle_do("step")
self.agents.do("assign_state")
self.datacollector.collect(self)
```

Fragmento de `DataCollector`:

```python
"moves_this_step": "moves_this_step",
"total_moves": "total_moves",
"mean_similarity": lambda m: (
    sum(agent.similarity_fraction for agent in m.agents) / len(m.agents)
    if len(m.agents) > 0 else 0
),
```

Fragmentos de sliders y gráficas:

```python
"mobility": Slider("Mobility", 0.8, 0.0, 1.0, 0.05),
"move_threshold": Slider("Move Threshold", 0.0, 0.0, 1.0, 0.05),
```

```python
HappyPlot = make_plot_component({"happy": "tab:green", "moves_this_step": "tab:purple"})
SimilarityPlot = make_plot_component({"mean_similarity": "tab:blue", "mean_homophily": "tab:orange"})
```

Efecto micro: un agente infeliz no siempre se mueve. Efecto macro esperado: puede reducirse la movilidad total, ralentizar la convergencia y dejar insatisfacción residual.

## 7. Comparación entre modelo original y modelo modificado

| Modelo | Regla original | Regla modificada | Variable nueva | Métrica nueva | Efecto esperado |
|---|---|---|---|---|---|
| Wolf-Sheep | Pasto homogéneo | Fertilidad heterogénea | `fertility` | No aplica | Distribución espacial de recurso más variable |
| Wolf-Sheep | Caza automática | Caza probabilística | `hunt_success_prob` | `SuccessfulHunts` | Menor presión depredadora efectiva |
| Schelling | Homofilia uniforme | Homofilia individual | `homophily_mean`, `homophily_std` | `mean_homophily` | Patrones espaciales menos uniformes |
| Schelling | Movimiento automático | Movimiento con fricción | `mobility`, `move_threshold` | `moves_this_step`, `total_moves`, `mean_similarity` | Menor movilidad y convergencia más lenta |

## 8. Visualizaciones usadas

Wolf-Sheep muestra la vista espacial de lobos, ovejas y pasto, la gráfica de `Wolves`, `Sheep`, `Grass` y la línea `SuccessfulHunts`. Los sliders nuevos son `Minimum Grass Fertility`, `Maximum Grass Fertility` y `Wolf Hunt Success Probability`.

Schelling muestra la vista espacial de agentes felices e infelices, la gráfica de `happy`, la línea `moves_this_step`, y la gráfica de `mean_similarity` y `mean_homophily`. Los sliders nuevos son `Mean Homophily`, `Homophily Std Dev`, `Mobility` y `Move Threshold`.

## 9. Comandos de ejecución

Activar entorno:

```powershell
cd "C:\Users\Rene Eduardo\Documents\Agentes\Mesa\mesa"
.\.venv\Scripts\Activate.ps1
```

Ejecutar Wolf-Sheep:

```powershell
cd "C:\Users\Rene Eduardo\Documents\Agentes\Mesa\mesa\mesa\examples\advanced\wolf_sheep"
solara run app.py
```

Ejecutar Schelling:

```powershell
cd "C:\Users\Rene Eduardo\Documents\Agentes\Mesa\mesa\mesa\examples\basic\schelling"
solara run app.py
```

Validación rápida:

```powershell
python -c "from mesa.examples.advanced.wolf_sheep.model import WolfSheep, WolfSheepScenario; w=WolfSheep(scenario=WolfSheepScenario(rng=42)); w.step(); print('wolf_sheep_ok', len(w.agents)); from mesa.examples.basic.schelling.model import Schelling, SchellingScenario; s=Schelling(scenario=SchellingScenario(rng=42)); s.step(); print('schelling_ok', len(s.agents))"
```

Resultado esperado:

```text
wolf_sheep_ok 533
schelling_ok 310
```

## 10. Evidencias recomendadas para la presentación

Capturas de código: `Wolf.feed`, `GrassPatch`, `WolfSheepScenario`, `DataCollector` de Wolf-Sheep, `SchellingAgent`, `SchellingScenario`, `DataCollector` de Schelling, sliders y gráficas en `app.py`.

Capturas de ejecución: terminal con `.venv` activado, terminal con `solara run app.py`, navegador mostrando Wolf-Sheep, navegador mostrando Schelling, gráficas con métricas nuevas y vista espacial de cada modelo.

## 11. Explicación micro-macro

Wolf-Sheep: cada celda de pasto tiene fertilidad diferente. Esto puede crear zonas donde el recurso se recupera más rápido y modificar la distribución de ovejas. Además, el lobo no siempre logra cazar, lo que reduce la presión depredadora efectiva y puede alterar las oscilaciones entre lobos y ovejas.

Schelling: cada agente tiene una tolerancia individual distinta. Esto puede generar zonas mixtas más persistentes. Además, un agente infeliz no siempre se mueve, lo que puede reducir la movilidad total, ralentizar la convergencia y dejar insatisfacción residual.

## 12. Propuesta de estructura para slides

| Diapositiva | Título sugerido | Puntos principales | Imagen/captura sugerida | Código sugerido |
|---|---|---|---|---|
| 1 | Título y objetivo | Mesa, ABM y modelos elegidos | Portada | No aplica |
| 2 | Requisitos | Dos modelos, código modificado, comparación | Resumen de asignación | No aplica |
| 3 | Plataforma Mesa | Agentes, espacio, DataCollector, Solara | Captura de interfaz | No aplica |
| 4 | Modelos seleccionados | Wolf-Sheep y Schelling | Tabla de modelos | No aplica |
| 5 | Wolf-Sheep original | Lobos, ovejas, pasto | Vista espacial | Fragmento mínimo de clases |
| 6 | Cambios en Wolf-Sheep | Fertilidad y caza imperfecta | Código modificado | `GrassPatch.get_eaten`, `Wolf.feed` |
| 7 | Métricas Wolf-Sheep | `Wolves`, `Sheep`, `Grass`, `SuccessfulHunts` | Gráfica Solara | `lineplot_component` |
| 8 | Schelling original | Homofilia y movimiento automático | Vista espacial | `assign_state` |
| 9 | Cambios en Schelling | Homofilia individual y movilidad | Código modificado | `agent_homophily`, `step` |
| 10 | Métricas Schelling | `happy`, `moves_this_step`, `mean_similarity` | Gráficas Solara | `HappyPlot`, `SimilarityPlot` |
| 11 | Comparación | Original vs modificado | Tabla comparativa | No aplica |
| 12 | Conclusiones | Validación y relación micro-macro | Smoke test | Resultado del smoke test |

## 13. Conclusiones

Se cumplió el uso de Mesa, se modificaron dos modelos clásicos, se agregaron variables nuevas, se mantuvo la arquitectura original, se agregaron métricas y visualizaciones, y se validó la ejecución. Los cambios permiten explicar la relación entre reglas individuales y comportamiento emergente.

## 14. Limitaciones

No se implementaron todos los cambios posibles del PDF. Se priorizó una implementación mínima y defendible. La comparación visual debe complementarse con capturas y métricas. Los resultados pueden variar por semilla aleatoria.

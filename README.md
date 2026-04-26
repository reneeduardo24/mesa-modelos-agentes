# Exploración y modificación de modelos clásicos en Mesa

Proyecto académico sobre modelos basados en agentes usando Mesa en Python. Se modificaron dos modelos clásicos de los ejemplos oficiales de Mesa para introducir nuevas variables, ejecutar versiones modificadas, visualizar resultados y explicar cómo reglas locales a nivel micro pueden alterar patrones emergentes a nivel macro.

Este repositorio no contiene el repositorio completo de Mesa. Contiene únicamente los archivos modificados necesarios para documentar y reproducir la entrega académica.

## Objetivo de la asignación

La asignación pide explorar modelos basados en agentes con Mesa en Python, seleccionar al menos dos modelos clásicos, modificar el código fuente para introducir nuevas variables o reglas, ejecutar el modelo original y el modificado, comparar resultados y explicar técnicamente cómo los cambios micro alteran el comportamiento emergente macro.

## Plataforma usada

La plataforma usada es Mesa en Python. Mesa permite definir agentes, espacios, reglas de interacción, recolección de datos y visualizaciones interactivas mediante Solara.

## Modelos modificados

| Modelo | Ruta oficial en Mesa | Ruta en este repositorio |
|---|---|---|
| Wolf-Sheep Predation | `mesa/examples/advanced/wolf_sheep/` | `modelos_modificados/wolf_sheep/` |
| Schelling Segregation | `mesa/examples/basic/schelling/` | `modelos_modificados/schelling/` |

## Cambios en Wolf-Sheep Predation

Se modificaron `agents.py`, `model.py` y `app.py`.

| Cambio | Variables o métricas | Descripción |
|---|---|---|
| Fertilidad heterogénea del pasto | `fertility`, `fertility_min`, `fertility_max` | Cada parche de pasto tiene una fertilidad propia que altera su tiempo de regeneración. |
| Caza imperfecta del lobo | `hunt_success_prob`, `successful_hunts`, `SuccessfulHunts` | El lobo ya no caza automáticamente; la caza depende de una probabilidad. |

## Cambios en Schelling Segregation

Se modificaron `agents.py`, `model.py` y `app.py`.

| Cambio | Variables o métricas | Descripción |
|---|---|---|
| Homofilia heterogénea | `homophily_mean`, `homophily_std`, `homophily` individual | Cada agente recibe una tolerancia individual limitada entre `0.0` y `1.0`. |
| Fricción de movilidad | `mobility`, `move_threshold`, `similarity_fraction`, `unhappiness_gap` | Un agente infeliz ya no se mueve automáticamente. |
| Métricas nuevas | `moves_this_step`, `total_moves`, `mean_similarity`, `mean_homophily` | Se agregaron indicadores para observar movilidad, similitud y tolerancia promedio. |

## Estructura del repositorio

```text
mesa-modelos-agentes/
├── README.md
├── documento_notebooklm_mesa.md
├── instrucciones_ejecucion.md
├── modelos_modificados/
│   ├── wolf_sheep/
│   │   ├── agents.py
│   │   ├── model.py
│   │   ├── app.py
│   │   └── Readme.md
│   └── schelling/
│       ├── agents.py
│       ├── model.py
│       ├── app.py
│       ├── Readme.md
│       └── resources/
└── evidencias/
    ├── capturas/
    └── resultados/
```

## Instalación y preparación

Clone este repositorio académico:

```powershell
git clone <URL_DEL_REPOSITORIO> mesa-modelos-agentes
cd mesa-modelos-agentes
```

Cree y active un entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Clone Mesa oficial como entorno de ejecución local:

```powershell
git clone https://github.com/mesa/mesa.git mesa-ejecucion
```

Instale Mesa y dependencias:

```powershell
cd mesa-ejecucion
python -m pip install -U pip
python -m pip install -e ".[rec]"
python -m pip install pandas numpy matplotlib plotly
cd ..
```

Copie los modelos modificados sobre las rutas oficiales de Mesa:

```powershell
Copy-Item ".\modelos_modificados\wolf_sheep\agents.py", ".\modelos_modificados\wolf_sheep\model.py", ".\modelos_modificados\wolf_sheep\app.py" -Destination ".\mesa-ejecucion\mesa\examples\advanced\wolf_sheep" -Force
Copy-Item ".\modelos_modificados\schelling\agents.py", ".\modelos_modificados\schelling\model.py", ".\modelos_modificados\schelling\app.py" -Destination ".\mesa-ejecucion\mesa\examples\basic\schelling" -Force
```

## Ejecución con Solara

Ejecutar Wolf-Sheep Predation:

```powershell
cd ".\mesa-ejecucion\mesa\examples\advanced\wolf_sheep"
solara run app.py
```

Ejecutar Schelling Segregation:

```powershell
cd ".\mesa-ejecucion\mesa\examples\basic\schelling"
solara run app.py
```

## Smoke test

Desde la raíz `mesa-ejecucion`, con el entorno virtual activado:

```powershell
cd ".\mesa-ejecucion"
python -c "from mesa.examples.advanced.wolf_sheep.model import WolfSheep, WolfSheepScenario; w=WolfSheep(scenario=WolfSheepScenario(rng=42)); w.step(); print('wolf_sheep_ok', len(w.agents)); from mesa.examples.basic.schelling.model import Schelling, SchellingScenario; s=Schelling(scenario=SchellingScenario(rng=42)); s.step(); print('schelling_ok', len(s.agents))"
```

Resultado esperado:

```text
wolf_sheep_ok 533
schelling_ok 310
```

## Relación micro-macro

En Wolf-Sheep, la fertilidad heterogénea cambia la regla local de regeneración del pasto. A nivel macro, esto puede crear zonas con mayor disponibilidad de recurso, alterar la distribución de ovejas y modificar la estabilidad del sistema depredador-presa. La caza imperfecta reduce la presión depredadora efectiva, lo que puede alterar la oscilación entre lobos y ovejas.

En Schelling, la homofilia individual cambia la regla local de satisfacción. A nivel macro, esto puede generar patrones espaciales menos uniformes y zonas mixtas más persistentes. La fricción de movilidad reduce el movimiento automático de agentes infelices, lo que puede ralentizar la convergencia y modificar el nivel de segregación observado.

## Nota académica

Los modelos fueron modificados a partir de ejemplos oficiales de Mesa con fines académicos. Este repositorio entrega únicamente los archivos necesarios para documentar, aplicar y demostrar las modificaciones, no una redistribución completa del proyecto Mesa.

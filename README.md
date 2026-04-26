# Exploración y modificación de modelos clásicos en Mesa

Proyecto académico sobre modelos basados en agentes usando Mesa en Python. Se modificaron dos modelos clásicos de los ejemplos oficiales de Mesa para introducir nuevas variables, ejecutar versiones modificadas, visualizar resultados y explicar cómo reglas locales a nivel micro pueden alterar patrones emergentes a nivel macro.

Este repositorio no contiene el repositorio completo de Mesa. Contiene los modelos modificados como paquete Python local y scripts para instalar Mesa como dependencia dentro de `.venv`, sin depender de otro checkout local.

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
├── pyproject.toml
├── requirements.txt
├── scripts/
│   ├── setup.ps1
│   ├── smoke_test.ps1
│   ├── run_wolf_sheep.ps1
│   └── run_schelling.ps1
├── modelos_modificados/
│   ├── __init__.py
│   ├── smoke_test.py
│   ├── wolf_sheep/
│   │   ├── __init__.py
│   │   ├── agents.py
│   │   ├── model.py
│   │   ├── app.py
│   │   └── Readme.md
│   └── schelling/
│       ├── __init__.py
│       ├── agents.py
│       ├── model.py
│       ├── app.py
│       ├── Readme.md
│       └── resources/
└── evidencias/
    ├── capturas/
    └── resultados/
```

## Instalación y preparación local

Clone este repositorio académico:

```powershell
git clone <URL_DEL_REPOSITORIO> mesa-modelos-agentes
cd mesa-modelos-agentes
```

Instale todo dentro de este repositorio:

```powershell
.\scripts\setup.ps1
```

El script crea `.venv`, instala este paquete en modo editable e instala Mesa desde GitHub con dependencias recomendadas. La versión de Mesa queda fijada en `pyproject.toml` para reproducibilidad.

Si PowerShell bloquea scripts, ejecute en esa terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\scripts\setup.ps1
```

## Ejecución con Solara

Ejecutar Wolf-Sheep Predation:

```powershell
.\scripts\run_wolf_sheep.ps1
```

Ejecutar Schelling Segregation:

```powershell
.\scripts\run_schelling.ps1
```

También se puede ejecutar manualmente desde la raíz, con `.venv` activado:

```powershell
solara run ".\modelos_modificados\wolf_sheep\app.py"
solara run ".\modelos_modificados\schelling\app.py"
```

## Smoke test

Desde la raíz del repositorio:

```powershell
.\scripts\smoke_test.ps1
```

O manualmente:

```powershell
.\.venv\Scripts\python.exe -m modelos_modificados.smoke_test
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

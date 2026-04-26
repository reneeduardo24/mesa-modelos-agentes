# Instrucciones de ejecución

Esta guía permite reproducir la ejecución de los modelos modificados sin subir el repositorio completo de Mesa a GitHub. El repositorio académico contiene solo los archivos modificados. Para ejecutar, se clona Mesa oficial como entorno local y se copian encima los archivos modificados.

## 1. Clonar el repositorio académico

```powershell
git clone <URL_DEL_REPOSITORIO> mesa-modelos-agentes
cd mesa-modelos-agentes
```

## 2. Crear entorno virtual

```powershell
python -m venv .venv
```

## 3. Activar entorno virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

Si PowerShell bloquea la activación del entorno, usar:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 4. Clonar Mesa oficial como entorno de ejecución

```powershell
git clone https://github.com/mesa/mesa.git mesa-ejecucion
```

## 5. Instalar Mesa y dependencias

```powershell
cd mesa-ejecucion
python -m pip install -U pip
python -m pip install -e ".[rec]"
python -m pip install pandas numpy matplotlib plotly
cd ..
```

## 6. Copiar los modelos modificados sobre Mesa oficial

Copiar Wolf-Sheep Predation:

```powershell
Copy-Item ".\modelos_modificados\wolf_sheep\agents.py", ".\modelos_modificados\wolf_sheep\model.py", ".\modelos_modificados\wolf_sheep\app.py" -Destination ".\mesa-ejecucion\mesa\examples\advanced\wolf_sheep" -Force
```

Copiar Schelling Segregation:

```powershell
Copy-Item ".\modelos_modificados\schelling\agents.py", ".\modelos_modificados\schelling\model.py", ".\modelos_modificados\schelling\app.py" -Destination ".\mesa-ejecucion\mesa\examples\basic\schelling" -Force
```

## 7. Ejecutar Wolf-Sheep Predation con Solara

```powershell
cd ".\mesa-ejecucion\mesa\examples\advanced\wolf_sheep"
solara run app.py
```

Abrir en el navegador la URL que muestre Solara, normalmente:

```text
http://localhost:8765
```

Para detener el servidor, volver a la terminal y presionar `Ctrl+C`.

## 8. Ejecutar Schelling Segregation con Solara

Desde la raíz del repositorio académico, con el entorno activado:

```powershell
cd ".\mesa-ejecucion\mesa\examples\basic\schelling"
solara run app.py
```

Abrir en el navegador la URL que muestre Solara, normalmente:

```text
http://localhost:8765
```

Para detener el servidor, volver a la terminal y presionar `Ctrl+C`.

## 9. Smoke test

Desde la raíz `mesa-ejecucion`, con el entorno activado:

```powershell
cd ".\mesa-ejecucion"
python -c "from mesa.examples.advanced.wolf_sheep.model import WolfSheep, WolfSheepScenario; w=WolfSheep(scenario=WolfSheepScenario(rng=42)); w.step(); print('wolf_sheep_ok', len(w.agents)); from mesa.examples.basic.schelling.model import Schelling, SchellingScenario; s=Schelling(scenario=SchellingScenario(rng=42)); s.step(); print('schelling_ok', len(s.agents))"
```

Resultado esperado:

```text
wolf_sheep_ok 533
schelling_ok 310
```

## 10. Sliders esperados en Solara

Wolf-Sheep Predation:

| Slider | Función |
|---|---|
| `Minimum Grass Fertility` | Fertilidad mínima del pasto |
| `Maximum Grass Fertility` | Fertilidad máxima del pasto |
| `Wolf Hunt Success Probability` | Probabilidad de caza exitosa del lobo |

Schelling Segregation:

| Slider | Función |
|---|---|
| `Mean Homophily` | Promedio de homofilia individual |
| `Homophily Std Dev` | Variación de homofilia entre agentes |
| `Mobility` | Probabilidad de movimiento de agentes infelices |
| `Move Threshold` | Insatisfacción mínima necesaria para moverse |

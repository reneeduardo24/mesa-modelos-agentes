# Instrucciones de ejecución

Esta guía permite reproducir los modelos modificados desde este mismo repositorio. No es necesario clonar ni abrir otro repositorio local de Mesa: Mesa se instala como dependencia dentro de `.venv`.

## 1. Clonar el repositorio académico

```powershell
git clone <URL_DEL_REPOSITORIO> mesa-modelos-agentes
cd mesa-modelos-agentes
```

## 2. Instalar dependencias locales

```powershell
.\scripts\setup.ps1
```

El script realiza estas acciones:

- Crea `.venv` si no existe.
- Instala este repositorio como paquete editable.
- Instala Mesa desde GitHub con dependencias recomendadas.
- Ejecuta el smoke test de ambos modelos.

Si PowerShell bloquea la ejecución de scripts, usar:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\scripts\setup.ps1
```

## 3. Ejecutar Wolf-Sheep Predation con Solara

```powershell
.\scripts\run_wolf_sheep.ps1
```

Abrir en el navegador la URL que muestre Solara, normalmente:

```text
http://localhost:8765
```

Para detener el servidor, volver a la terminal y presionar `Ctrl+C`.

## 4. Ejecutar Schelling Segregation con Solara

```powershell
.\scripts\run_schelling.ps1
```

Abrir en el navegador la URL que muestre Solara, normalmente:

```text
http://localhost:8765
```

Para detener el servidor, volver a la terminal y presionar `Ctrl+C`.

## 5. Smoke test

Desde la raíz del repositorio:

```powershell
.\scripts\smoke_test.ps1
```

Resultado esperado:

```text
wolf_sheep_ok 533
schelling_ok 310
```

## 6. Ejecución manual opcional

Con `.venv` instalado, también se puede ejecutar directamente:

```powershell
.\.venv\Scripts\python.exe -m modelos_modificados.smoke_test
.\.venv\Scripts\solara.exe run ".\modelos_modificados\wolf_sheep\app.py"
.\.venv\Scripts\solara.exe run ".\modelos_modificados\schelling\app.py"
```

## 7. Sliders esperados en Solara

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

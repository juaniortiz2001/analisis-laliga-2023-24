# Análisis Estadístico de La Liga 2023-24

Trabajo Práctico Integrador para la cátedra de **Organización Empresarial** de la
Tecnicatura Universitaria en Programación a Distancia (UTN).

Este proyecto procesa los datos de la temporada 2023-24 de La Liga (Primera División
de España) y genera indicadores estadísticos por equipo, junto con visualizaciones
comparativas, aplicando un flujo de control de versiones con Git/GitHub
y gestión ágil con Jira.

## Visión y Objetivos

- **Visión:** demostramos la integración de herramientas de gestión organizacional
  (Jira, Scrum) con prácticas modernas en un flujo de trabajo reproducible.
- **Objetivos:**
  - Calcular la tabla final de posiciones de La Liga 2023-24 a partir de los
    resultados de los partidos.
  - Computar indicadores por equipo: partidos jugados, victorias/empates/derrotas,
    goles a favor, goles en contra, diferencia de gol y puntos.
  - Calcular el promedio de goles por partido (global y por equipo).
  - Generar visualizaciones comparativas (Gráficos) del rendimiento entre equipos.

## Dataset

- **Fuente:** [football-data.co.uk](https://www.football-data.co.uk/spainm.php) (CSV abierto, sin autenticación)
- **Archivo esperado:** `datos/SP1.csv`
- **Temporada:** 2023-24 (Primera División española)
- **Variables relevantes:** equipo local (`HomeTeam`), equipo visitante (`AwayTeam`),
  goles del local (`FTHG`), goles del visitante (`FTAG`), resultado final (`FTR`).

## Estructura del repositorio

analisis-laliga-2023-24/
├── scripts/        # Código Python del análisis
├── datos/          # Dataset de entrada (CSV)
├── resultados/     # Tabla de posiciones (CSV) y gráficos (PNG) generados
├── README.md       # Este archivo
├── .gitignore      # Reglas de archivos ignorados
└── LICENSE         # Licencia MIT

## Cómo reproducir el análisis

El flujo está pensado para ejecutarse desde **Google Colab** (sin instalación local):

1. Clonar el repositorio:

   git clone https://github.com/juaniortiz2001/analisis-laliga-2023-24.git
   cd analisis-laliga-2023-24


2. Descargar el dataset `SP1.csv` desde football-data.co.uk y colocarlo en
   la carpeta `datos/`.

3. Ejecutar el script principal:

   python scripts/analisis_laliga.py


4. Revisar los archivos generados en `resultados/`:
   - `tabla_posiciones.csv`
   - `grafico_goles_por_equipo.png`
   - `grafico_gf_vs_gc.png`

## Tecnologías

- **Lenguaje:** Python 3
- **Librerías:** pandas, matplotlib
- **Entorno:** Google Colab
- **Control de versiones:** Git + GitHub
- **Gestión de tareas:** Jira (Scrum)

## Trazabilidad y Gestión

El proyecto se gestiona en Jira siguiendo el marco **Scrum** con un único Sprint:

- **Tablero Jira:** https://juanignaciotupad.atlassian.net/jira/software/projects/LIGA/boards/1
- **Convención de commits:** `LIGA-N: <descripción>` (Conventional Commits con ID de issue).

## Autoría

- **Alumno:** Juan Ignacio Ortiz
- **Cátedra:** Organización Empresarial (TUPAD - UTN)
- **Año:** 2026

## Licencia

Distribuido bajo Licencia MIT. Ver `LICENSE` para más detalles.

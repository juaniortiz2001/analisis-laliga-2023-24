"""
Análisis Estadístico de La Liga 2023-24
Issue Jira: LIGA-6
Autor: Juan Ignacio Ortiz

Procesa los partidos de La Liga 2023-24 y genera:
- Tabla de posiciones (CSV) con PJ, V, E, D, GF, GC, DG, Puntos.
- Gráfico de barras: Goles a Favor por equipo.
- Gráfico de dispersión: GF vs GC por equipo.
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

# --- Rutas relativas al repo (reproducible desde un clone limpio) ---
RUTA_DATOS      = os.path.join("datos", "SP1.csv")
RUTA_RESULTADOS = "resultados"
os.makedirs(RUTA_RESULTADOS, exist_ok=True)


def cargar_partidos(ruta_csv):
    """Carga el CSV de partidos y deja sólo las columnas que vamos a usar."""
    df = pd.read_csv(ruta_csv)
    return df[["HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR"]].copy()


def calcular_tabla(df):
    """
    Construye la tabla de posiciones recorriendo los partidos.
    Por cada partido sumamos a los dos equipos: PJ, GF, GC, V/E/D y puntos.
    En fútbol: V=3pts, E=1pt, D=0pts.
    """
    equipos = sorted(set(df["HomeTeam"]).union(df["AwayTeam"]))
    tabla = {e: {"PJ": 0, "V": 0, "E": 0, "D": 0,
                 "GF": 0, "GC": 0, "Pts": 0} for e in equipos}

    for _, p in df.iterrows():
        local, visit = p["HomeTeam"], p["AwayTeam"]
        gl, gv = int(p["FTHG"]), int(p["FTAG"])

        # Partidos jugados y goles
        tabla[local]["PJ"] += 1; tabla[visit]["PJ"] += 1
        tabla[local]["GF"] += gl; tabla[local]["GC"] += gv
        tabla[visit]["GF"] += gv; tabla[visit]["GC"] += gl

        # Resultado: H=local gana, A=visitante gana, D=empate
        if p["FTR"] == "H":
            tabla[local]["V"] += 1; tabla[local]["Pts"] += 3
            tabla[visit]["D"] += 1
        elif p["FTR"] == "A":
            tabla[visit]["V"] += 1; tabla[visit]["Pts"] += 3
            tabla[local]["D"] += 1
        else:
            tabla[local]["E"] += 1; tabla[local]["Pts"] += 1
            tabla[visit]["E"] += 1; tabla[visit]["Pts"] += 1

    df_tabla = pd.DataFrame(tabla).T
    df_tabla["DG"] = df_tabla["GF"] - df_tabla["GC"]
    df_tabla = df_tabla[["PJ", "V", "E", "D", "GF", "GC", "DG", "Pts"]]
    # Orden oficial: puntos, luego diferencia de gol, luego goles a favor
    df_tabla = df_tabla.sort_values(by=["Pts", "DG", "GF"], ascending=False)
    return df_tabla


def grafico_goles(df_tabla, ruta_salida):
    """Barras horizontales con GF por equipo (ordenado de mayor a menor)."""
    datos = df_tabla.sort_values("GF", ascending=True)
    plt.figure(figsize=(10, 8))
    plt.barh(datos.index, datos["GF"], color="steelblue")
    plt.xlabel("Goles a Favor")
    plt.title("La Liga 2023-24: Goles a Favor por equipo")
    plt.tight_layout()
    plt.savefig(ruta_salida, dpi=120)
    plt.close()


def grafico_gf_vs_gc(df_tabla, ruta_salida):
    """Dispersión GF vs GC: ataque vs defensa de un vistazo."""
    plt.figure(figsize=(9, 7))
    plt.scatter(df_tabla["GF"], df_tabla["GC"], s=60, color="darkred")
    for equipo, fila in df_tabla.iterrows():
        plt.annotate(equipo, (fila["GF"], fila["GC"]),
                     fontsize=8, xytext=(4, 4), textcoords="offset points")
    plt.xlabel("Goles a Favor")
    plt.ylabel("Goles en Contra")
    plt.title("La Liga 2023-24: Ataque vs Defensa")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(ruta_salida, dpi=120)
    plt.close()


def main():
    df = cargar_partidos(RUTA_DATOS)
    tabla = calcular_tabla(df)

    # Promedio de goles por partido (suma de goles / cantidad de partidos)
    promedio = (df["FTHG"].sum() + df["FTAG"].sum()) / len(df)
    print(f"Promedio de goles por partido: {promedio:.2f}")
    print(f"\nTOP 5:")
    print(tabla.head())

    # Persistir resultados
    tabla.to_csv(os.path.join(RUTA_RESULTADOS, "tabla_posiciones.csv"))
    grafico_goles(tabla, os.path.join(RUTA_RESULTADOS, "grafico_goles_por_equipo.png"))
    grafico_gf_vs_gc(tabla, os.path.join(RUTA_RESULTADOS, "grafico_gf_vs_gc.png"))
    print("\n✓ Archivos generados en /resultados")


if __name__ == "__main__":
    main()

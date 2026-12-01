"""Gráficos del Final 25/11/2026 de PyE, Ejercicio 3 (app/contenido/pye/evaluacion/finales/2026-11-25-final/).

Ej. 3: el árbol de las rutas A y B, nivel por nivel: primero con p y 1 − p (el peso que falta),
después las ramas de rechazo, los productos en función de p y, al final, el árbol con p = 0,6.
Rellena el <svg> que está dentro de cada <div class="pd-grafico" data-g="NOMBRE"> (el pie no se toca).
Uso, desde la raíz del repo:  python fuentes/pye/graficos_final_2026_11_25_ej3.py
"""
import glob
import re
from fractions import Fraction

CARPETA = "app/contenido/pye/evaluacion/finales/2026-11-25-final"

# Control de los números del ejercicio (exactos, con fracciones).
p = (Fraction(44, 1000) - Fraction(8, 100)) / (Fraction(2, 100) - Fraction(8, 100))
assert p == Fraction(3, 5)
assert (1 - p) * Fraction(8, 100) / Fraction(44, 1000) == Fraction(8, 11)


def arbol(niveles):
    """niveles = 1 (ruta, con p y 1 − p), 2 (+ rechazo), 3 (+ productos con p) o 4 (árbol con p = 0,6)."""
    con_p = niveles < 4
    pa, pb = ("p", "1 − p") if con_p else ("0,6", "0,4")
    if con_p:
        prods = ["P(A∩R) = p · 0,02 = 0,02p",
                 "P(A∩R') = p · 0,98 = 0,98p",
                 "P(B∩R) = (1 − p) · 0,08 = 0,08(1 − p)",
                 "P(B∩R') = (1 − p) · 0,92 = 0,92(1 − p)"]
        pie = ["terminan en R: 0,02p + 0,08(1 − p) = 0,044"]
    else:
        prods = ["P(A∩R) = 0,6 · 0,02 = 0,012",
                 "P(A∩R') = 0,6 · 0,98 = 0,588",
                 "P(B∩R) = 0,4 · 0,08 = 0,032",
                 "P(B∩R') = 0,4 · 0,92 = 0,368"]
        pie = ["terminan en R: 0,012 + 0,032 = 0,044",
               "suma: 0,012 + 0,588 + 0,032 + 0,368 = 1"]
    ramas = [("A", pa, [("R", "0,02", prods[0]), ("R'", "0,98", prods[1])]),
             ("B", pb, [("R", "0,08", prods[2]), ("R'", "0,92", prods[3])])]
    cols, x_prod = [30, 190, 350], 392
    hojas_y = [56 + 46 * i for i in range(4)]
    nodos_y = [(hojas_y[0] + hojas_y[1]) / 2, (hojas_y[2] + hojas_y[3]) / 2]
    raiz_y = sum(nodos_y) / 2
    s = [f'  <text class="rotulo" x="{cols[1]}" y="18" text-anchor="middle">Ruta</text>']
    if niveles >= 2:
        s.append(f'  <text class="rotulo" x="{cols[2]}" y="18" text-anchor="middle">Resultado</text>')
    if niveles >= 3:
        s.append(f'  <text class="rotulo" x="{x_prod}" y="18" text-anchor="start">Producto de las ramas</text>')
    s.append(f'  <circle class="punto" cx="{cols[0]}" cy="{raiz_y:.1f}" r="4"/>')
    for i, (ev, pr, hijos) in enumerate(ramas):
        ny = nodos_y[i]
        a, b = cols[0] + 4, cols[1] - 16
        dy = -8 if ny < raiz_y else 18
        s += [f'  <line class="eje" x1="{a}" y1="{raiz_y:.1f}" x2="{b}" y2="{ny:.1f}"/>',
              f'  <text class="rotulo" x="{(a + b) / 2:.1f}" y="{(raiz_y + ny) / 2 + dy:.1f}" text-anchor="middle">{pr}</text>',
              f'  <text class="valor" x="{cols[1] - 6}" y="{ny + 5:.1f}">{ev}</text>']
        if niveles < 2:
            continue
        for j, (ev2, p2, prod) in enumerate(hijos):
            hy = hojas_y[2 * i + j]
            a, b = cols[1] + 14, cols[2] - 16
            dy = -6 if hy < ny else 16
            s += [f'  <line class="eje" x1="{a}" y1="{ny:.1f}" x2="{b}" y2="{hy:.1f}"/>',
                  f'  <text class="rotulo" x="{(a + b) / 2:.1f}" y="{(ny + hy) / 2 + dy:.1f}" text-anchor="middle">{p2}</text>',
                  f'  <text class="valor" x="{cols[2] - 6}" y="{hy + 5:.1f}">{ev2}</text>']
            if niveles >= 3:
                clase = "valor" if ev2 == "R" else "rotulo"
                s.append(f'  <text class="{clase}" x="{x_prod}" y="{hy + 5:.1f}">{prod}</text>')
    if niveles >= 3:
        for k, linea in enumerate(pie):
            s.append(f'  <text class="rotulo" x="{x_prod}" y="{hojas_y[-1] + 34 + 20 * k:.1f}">{linea}</text>')
    alto = {1: 230, 2: 230, 3: 250, 4: 270}[niveles]
    arias = {1: "Paso 1: el primer nivel del árbol: ruta A con probabilidad p y ruta B con 1 − p",
             2: "Paso 2: el árbol con el segundo nivel: de A salen rechazado R con 0,02 y no rechazado R' con "
                "0,98; de B salen R con 0,08 y R' con 0,92",
             3: "Paso 3: el producto de cada camino en función de p: 0,02p; 0,98p; 0,08(1 − p) y 0,92(1 − p); "
                "los que terminan en R suman 0,044",
             4: "Árbol de probabilidades: ruta A 0,6 y ruta B 0,4; de A salen rechazado 0,02 y no rechazado "
                "0,98; de B, rechazado 0,08 y no rechazado 0,92; a la derecha, el producto de cada camino: "
                "0,012; 0,588; 0,032 y 0,368; los que terminan en R suman 0,044 y los cuatro suman 1"}
    return "\n".join([f'<svg viewBox="0 0 660 {alto}" role="img" aria-label="{arias[niveles]}" '
                      f'style="max-width:100%;height:auto">'] + s + ["</svg>"])


GRAFICOS = {
    "f1125-ej3-n1": lambda: arbol(1),
    "f1125-ej3-n2": lambda: arbol(2),
    "f1125-ej3-n3": lambda: arbol(3),
    "f1125-ej3-arbol": lambda: arbol(4),
}


def main():
    usados = set()
    for ruta in sorted(glob.glob(f"{CARPETA}/*.html")):
        texto = open(ruta, encoding="utf-8").read()
        nuevo = texto
        for nombre, fn in GRAFICOS.items():
            patron = re.compile(r'(<div class="pd-grafico" data-g="' + nombre + r'">\s*)<svg.*?</svg>', re.S)
            if patron.search(nuevo):
                usados.add(nombre)
            nuevo = patron.sub(lambda m: m.group(1) + fn(), nuevo)
        if nuevo != texto:
            open(ruta, "w", encoding="utf-8", newline="\n").write(nuevo)
            print("actualizado", ruta)
    for nombre in GRAFICOS:
        if nombre not in usados:
            print("sin usar:", nombre)


if __name__ == "__main__":
    main()

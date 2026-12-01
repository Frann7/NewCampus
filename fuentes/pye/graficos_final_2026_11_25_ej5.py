"""Gráficos del Final 25/11/2026 de PyE, Ejercicio 5 (app/contenido/pye/evaluacion/finales/2026-11-25-final/).

Ej. 5: los dos diagramas de caja de los tiempos de respuesta (versiones A y B), como en el examen;
la lectura de cada caja paso a paso (líneas punteadas desde cada borde al eje, con su valor) y las
vallas de atípicos de las dos versiones.
Rellena el <svg> que está dentro de cada <div class="pd-grafico" data-g="NOMBRE"> (el pie no se toca).
Uso, desde la raíz del repo:  python fuentes/pye/graficos_final_2026_11_25_ej5.py
"""
import glob
import re

CARPETA = "app/contenido/pye/evaluacion/finales/2026-11-25-final"

# Lo leído del examen: (bigote izquierdo, Q1, mediana, Q3, bigote derecho, puntos aislados)
A = (20, 25, 30, 35, 45, [60])
B = (10, 25, 40, 55, 70, [])


def c(v):
    return f"{v:g}".replace(".", ",").replace("-", "−")


def svg(alto, aria, cuerpo):
    return "\n".join([f'<svg viewBox="0 0 620 {alto}" role="img" aria-label="{aria}" style="max-width:100%;height:auto">']
                     + cuerpo + ["</svg>"])


class Escala:
    """Eje horizontal de v0 a v1 que ocupa de 100 a 580 px."""

    def __init__(self, v0, v1, y_eje):
        self.v0, self.v1, self.y = v0, v1, y_eje
        self.k = 480 / (v1 - v0)

    def x(self, v):
        return 100 + self.k * (v - self.v0)

    def eje(self, marca, rotulo):
        s = [f'  <line class="eje" x1="{self.x(self.v0) - 10:.1f}" y1="{self.y}" x2="{self.x(self.v1) + 10:.1f}" y2="{self.y}"/>']
        v = self.v0
        while v <= self.v1:
            largo = 5 if v % rotulo == 0 else 3
            s.append(f'  <line class="eje" x1="{self.x(v):.1f}" y1="{self.y - largo}" x2="{self.x(v):.1f}" y2="{self.y + largo}"/>')
            if v % rotulo == 0:
                s.append(f'  <text class="rotulo" x="{self.x(v):.1f}" y="{self.y + 20}" text-anchor="middle">{c(v)}</text>')
            v += marca
        s.append(f'  <text class="rotulo" x="340" y="{self.y + 42}" text-anchor="middle">Tiempo de respuesta (ms)</text>')
        return s


def caja(e, datos, yc, h=40, nombre=None):
    """La caja con su mediana, los dos bigotes y los puntos aislados (como en el examen)."""
    bi, q1, me, q3, bd, aislados = datos
    top, bot = yc - h / 2, yc + h / 2
    s = []
    if nombre:
        s.append(f'  <text class="rotulo" x="88" y="{yc + 5}" text-anchor="end">{nombre}</text>')
    s += [f'  <line x1="{e.x(bi):.1f}" y1="{yc}" x2="{e.x(q1):.1f}" y2="{yc}" stroke="currentColor" stroke-width="2"/>',
          f'  <line x1="{e.x(q3):.1f}" y1="{yc}" x2="{e.x(bd):.1f}" y2="{yc}" stroke="currentColor" stroke-width="2"/>',
          f'  <line x1="{e.x(bi):.1f}" y1="{yc - 10}" x2="{e.x(bi):.1f}" y2="{yc + 10}" stroke="currentColor" stroke-width="2"/>',
          f'  <line x1="{e.x(bd):.1f}" y1="{yc - 10}" x2="{e.x(bd):.1f}" y2="{yc + 10}" stroke="currentColor" stroke-width="2"/>',
          f'  <rect class="area suave" x="{e.x(q1):.1f}" y="{top}" width="{e.x(q3) - e.x(q1):.1f}" height="{h}"/>',
          f'  <rect x="{e.x(q1):.1f}" y="{top}" width="{e.x(q3) - e.x(q1):.1f}" height="{h}" fill="none" stroke="currentColor" stroke-width="2"/>',
          f'  <line x1="{e.x(me):.1f}" y1="{top}" x2="{e.x(me):.1f}" y2="{bot}" stroke="currentColor" stroke-width="3"/>']
    for v in aislados:
        s.append(f'  <circle class="punto" cx="{e.x(v):.1f}" cy="{yc}" r="4"/>')
    return s


# ---------------------------------------------------------------- consigna: los dos diagramas

def consigna():
    e = Escala(10, 70, 210)
    s = caja(e, A, 70, nombre="Versión A") + caja(e, B, 150, nombre="Versión B") + e.eje(5, 10)
    return svg(265, "Dos diagramas de caja horizontales sobre el mismo eje, tiempo de respuesta de 10 a 70 ms. "
               "Versión A, arriba: bigote desde 20, caja de 25 a 35 con la mediana en 30, bigote hasta 45 y un "
               "punto aislado en 60. Versión B, abajo: bigote desde 10, caja de 25 a 55 con la mediana en 40 y "
               "bigote hasta 70, sin puntos aislados", s)


# ---------------------------------------------------------------- lectura de cada caja

def lectura(datos, nombre, rotulos, aria):
    """Cada borde baja con una línea punteada hasta el eje; arriba, qué es; abajo, su valor."""
    e = Escala(10, 70, 210)
    yc, h = 95, 40
    bi, q1, me, q3, bd, aislados = datos
    valores = [bi, q1, me, q3, bd] + aislados
    s = []
    for v, r in zip(valores, rotulos):
        arranque = yc + h / 2 if v in (q1, me, q3) else yc + (10 if v in (bi, bd) else 5)
        # la línea se corta donde va el número, para que no lo tache
        s += [f'  <line class="guia" x1="{e.x(v):.1f}" y1="{arranque}" x2="{e.x(v):.1f}" y2="{e.y - 26}"/>',
              f'  <line class="guia" x1="{e.x(v):.1f}" y1="{e.y - 6}" x2="{e.x(v):.1f}" y2="{e.y}"/>',
              f'  <text class="valor" x="{e.x(v):.1f}" y="{e.y - 10}" text-anchor="middle">{c(v)}</text>',
              f'  <text class="rotulo" x="{e.x(v):.1f}" y="{yc - h / 2 - 12}" text-anchor="middle">{r}</text>']
    s = caja(e, datos, yc, h, nombre) + s + e.eje(5, 10)
    return svg(265, aria, s)


def lectura_a():
    return lectura(A, "Versión A", ["mín", "Q1", "Me", "Q3", "fin del bigote", "punto aislado = máx"],
                   "Lectura de la versión A: líneas punteadas desde cada borde hasta el eje. Mínimo 20, Q1 25, "
                   "mediana 30, Q3 35, fin del bigote 45 y punto aislado 60, que es el máximo")


def lectura_b():
    return lectura(B, "Versión B", ["mín", "Q1", "Me", "Q3", "máx"],
                   "Lectura de la versión B: líneas punteadas desde cada borde hasta el eje. Mínimo 10, Q1 25, "
                   "mediana 40, Q3 55 y máximo 70")


# ---------------------------------------------------------------- vallas de atípicos

def vallas():
    e = Escala(-20, 100, 220)
    filas = [(A, "Versión A", 70, (10, 50)), (B, "Versión B", 160, (-20, 100))]
    s = []
    for datos, nombre, yc, (li, ls) in filas:
        for v in (li, ls):
            s += [f'  <line class="guia" x1="{e.x(v):.1f}" y1="{yc - 32}" x2="{e.x(v):.1f}" y2="{yc + 32}"/>',
                  f'  <text class="rotulo" x="{e.x(v):.1f}" y="{yc - 38}" text-anchor="middle">valla {c(v)}</text>']
        s += caja(e, datos, yc, 30, nombre)
    s.append(f'  <text class="valor" x="{e.x(60):.1f}" y="{70 + 24}" text-anchor="middle">60: atípico</text>')
    s += e.eje(10, 20)
    return svg(275, "Las dos cajas sobre un eje de −20 a 100 ms con sus vallas punteadas. Versión A: vallas en 10 "
               "y 50; el punto 60 queda afuera de la valla 50, es atípico. Versión B: vallas en −20 y 100; todos "
               "los datos, de 10 a 70, quedan adentro", s)


GRAFICOS = {
    "f1125-ej5-consigna": consigna,
    "f1125-ej5-lectura-a": lectura_a,
    "f1125-ej5-lectura-b": lectura_b,
    "f1125-ej5-vallas": vallas,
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

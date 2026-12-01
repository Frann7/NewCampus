"""Gráficos del Final 25/11/2026 de PyE, ejercicio 2 (app/contenido/pye/evaluacion/finales/2026-11-25-final/).

Ej. 2: X = reintentos (0 a 3) reconstruida desde su acumulada. Bastones de f(x) y escalera de F(x),
armados paso a paso (ejes → bastones; ejes → tramos → puntos → saltos), y los bastones del inciso b
con el universo X ≥ 1 marcado.
Rellena el <svg> que está dentro de cada <div class="pd-grafico" data-g="NOMBRE"> (el pie no se toca).
Uso, desde la raíz del repo:  python fuentes/pye/graficos_final_2026_11_25_ej2.py
"""
import glob
import re

CARPETA = "app/contenido/pye/evaluacion/finales/2026-11-25-final"

ACUM = [0.10, 0.35, 0.75, 1.00]                                    # F(0) a F(3); F(3) = 1
F_X = [round(ACUM[0], 2)] + [round(ACUM[i] - ACUM[i - 1], 2) for i in range(1, 4)]   # 0,10 0,25 0,40 0,25
assert abs(sum(F_X) - 1) < 1e-9
B = 215                                                            # base de todos los gráficos


def num(v, dec=2):
    return f"{v:.{dec}f}".replace(".", ",")


def abrir(alto, aria):
    return [f'<svg viewBox="0 0 620 {alto}" role="img" aria-label="{aria}">']


# ---------------------------------------------------------------- f(x): bastones

def bx(x):          # x = 0 en 110 px, 130 px por unidad
    return 110 + 130 * x


def by(p):          # 0,1 de altura = 40 px
    return B - 400 * p


def ejes_f(aria):
    s = abrir(260, aria)
    s += [f'  <line class="eje" x1="50" y1="{B}" x2="590" y2="{B}"/>',
          f'  <line class="eje" x1="50" y1="{B}" x2="50" y2="30"/>']
    for p in (0.1, 0.2, 0.3, 0.4):
        s += [f'  <line class="guia" x1="50" y1="{by(p):g}" x2="580" y2="{by(p):g}"/>',
              f'  <text class="rotulo" x="42" y="{by(p) + 4:g}" text-anchor="end">{num(p, 1)}</text>']
    s.append('  <text class="rotulo" x="42" y="30" text-anchor="end">f(x)</text>')
    for x in range(4):
        s += [f'  <line class="eje" x1="{bx(x)}" y1="{B}" x2="{bx(x)}" y2="{B + 6}"/>',
              f'  <text class="rotulo" x="{bx(x)}" y="236" text-anchor="middle">{x}</text>']
    s.append('  <text class="rotulo" x="590" y="236" text-anchor="middle">x</text>')
    return s


def f_ejes():
    s = ejes_f("Paso 2: los ejes del gráfico de f(x). Horizontal x de 0 a 3; vertical f(x) marcado en 0,1, "
               "0,2, 0,3 y 0,4, con líneas punteadas para leer la altura")
    s.append("</svg>")
    return "\n".join(s)


def f_bastones():
    s = ejes_f("Gráfico de bastones de f(x): alturas 0,10; 0,25; 0,40 y 0,25 en x = 0, 1, 2 y 3")
    for x, p in enumerate(F_X):
        s.append(f'  <line class="corte" style="stroke-width:6" x1="{bx(x)}" y1="{B}" x2="{bx(x)}" y2="{by(p):g}"/>')
    for x, p in enumerate(F_X):
        s.append(f'  <text class="valor" x="{bx(x)}" y="{by(p) - 8.5:g}" text-anchor="middle">{num(p)}</text>')
    s.append("</svg>")
    return "\n".join(s)


def f_condicional():
    """Inciso b: el 0 queda afuera; el universo nuevo es X ≥ 1 (0,90) y el 2 se lleva 0,40."""
    s = ejes_f("Inciso b: bastones de f(x) con el de x = 0 tachado porque queda afuera; los de 1, 2 y 3 "
               "forman el universo nuevo X ≥ 1, que suma 0,90, y el de 2, resaltado, vale 0,40")
    s[0] = s[0].replace('0 620 260', '0 620 290')
    for x, p in enumerate(F_X):
        if x == 0:
            s.append(f'  <line class="guia" style="stroke-width:3" x1="{bx(x)}" y1="{B}" x2="{bx(x)}" y2="{by(p):g}"/>')
            s.append(f'  <text class="rotulo" x="{bx(x)}" y="{by(p) - 8.5:g}" text-anchor="middle">0,10 (afuera)</text>')
            continue
        estilo = "stroke:var(--practica);stroke-width:8" if x == 2 else "stroke-width:6"
        s.append(f'  <line class="corte" style="{estilo}" x1="{bx(x)}" y1="{B}" x2="{bx(x)}" y2="{by(p):g}"/>')
        s.append(f'  <text class="valor" x="{bx(x)}" y="{by(p) - 8.5:g}" text-anchor="middle">{num(p)}</text>')
    # llave debajo del eje: de 1 a 3
    y = 256
    s += [f'  <line class="flecha" x1="{bx(1)}" y1="{y}" x2="{bx(3)}" y2="{y}"/>',
          f'  <line class="flecha" x1="{bx(1)}" y1="{y - 5}" x2="{bx(1)}" y2="{y + 5}"/>',
          f'  <line class="flecha" x1="{bx(3)}" y1="{y - 5}" x2="{bx(3)}" y2="{y + 5}"/>',
          f'  <text class="valor" x="{bx(2)}" y="{y + 22}" text-anchor="middle">'
          f'X ≥ 1: 0,25 + 0,40 + 0,25 = 0,90</text>']
    s.append("</svg>")
    return "\n".join(s)


# ---------------------------------------------------------------- F(x): escalera

def ax(x):          # x = 0 en 130 px, 110 px por unidad (el eje vertical queda en 60, aparte del salto en 0)
    return 130 + 110 * x


def ay(p):          # F = 1 a 170 px de la base
    return B - 170 * p


def ejes_F(aria):
    s = abrir(260, aria)
    s += [f'  <line class="eje" x1="30" y1="{B}" x2="600" y2="{B}"/>',
          f'  <line class="eje" x1="60" y1="222" x2="60" y2="30"/>',
          f'  <line class="guia" x1="60" y1="{ay(1):g}" x2="590" y2="{ay(1):g}"/>',
          f'  <text class="rotulo" x="52" y="{ay(1) + 4:g}" text-anchor="end">1</text>',
          '  <text class="rotulo" x="68" y="34">F(x)</text>']
    for x in range(4):
        s += [f'  <line class="eje" x1="{ax(x)}" y1="{B}" x2="{ax(x)}" y2="{B + 6}"/>',
              f'  <text class="rotulo" x="{ax(x)}" y="238" text-anchor="middle">{x}</text>']
    s.append('  <text class="rotulo" x="605" y="238" text-anchor="middle">x</text>')
    return s


def tramos():
    s = [f'  <line class="corte" style="stroke-width:3" x1="30" y1="{B}" x2="{ax(0)}" y2="{B}"/>']
    for x in range(4):
        fin = ax(x + 1) if x < 3 else 590
        s.append(f'  <line class="corte" style="stroke-width:3" x1="{ax(x)}" y1="{ay(ACUM[x]):g}" '
                 f'x2="{fin}" y2="{ay(ACUM[x]):g}"/>')
    for x in range(3):          # el 1 ya está rotulado en el eje
        s.append(f'  <text class="valor" x="{ax(x) + 55}" y="{ay(ACUM[x]) - 8.5:g}" text-anchor="middle">'
                 f'{num(ACUM[x])}</text>')
    return s


def puntos():
    previo = [0] + ACUM[:3]
    s = []
    for x in range(4):
        s.append(f'  <circle class="campana" style="stroke-width:2" cx="{ax(x)}" cy="{ay(previo[x]):g}" r="4"/>')
    for x in range(4):
        s.append(f'  <circle class="punto" cx="{ax(x)}" cy="{ay(ACUM[x]):g}" r="4.5"/>')
    return s


def F_ejes():
    s = ejes_F("Paso 2: los ejes del gráfico de F(x). Horizontal x de 0 a 3; vertical F(x) hasta 1, con una "
               "línea punteada en altura 1")
    s.append("</svg>")
    return "\n".join(s)


def F_tramos():
    s = ejes_F("Paso 3: los tramos horizontales de F(x): 0 antes de 0, luego 0,10; 0,35; 0,75 y 1 desde x = 3")
    s += tramos()
    s.append("</svg>")
    return "\n".join(s)


def F_escalera():
    s = ejes_F("Gráfico en escalera de F(x): 0 antes de 0, luego 0,10; 0,35; 0,75 y 1 desde x = 3, con punto "
               "lleno arriba y vacío abajo en cada salto")
    s += tramos()
    s += puntos()
    s.append("</svg>")
    return "\n".join(s)


def F_saltos():
    s = ejes_F("Paso 5: la escalera con la altura de cada salto marcada: 0,10 en x = 0, 0,25 en x = 1, "
               "0,40 en x = 2 y 0,25 en x = 3, que son los valores de f(x)")
    s += tramos()
    previo = [0] + ACUM[:3]
    for x in range(4):
        y1, y2 = ay(previo[x]), ay(ACUM[x])
        s.append(f'  <line class="guia" style="stroke:var(--practica)" x1="{ax(x)}" y1="{y1:g}" x2="{ax(x)}" y2="{y2:g}"/>')
        s.append(f'  <text class="rotulo" x="{ax(x) + 10}" y="{(y1 + y2) / 2 + 4.5:g}" text-anchor="start">'
                 f'f({x}) = {num(F_X[x])}</text>')
    s += puntos()
    s.append("</svg>")
    return "\n".join(s)


GRAFICOS = {
    "f1125-ej2-f-ejes": f_ejes,
    "f1125-ej2-f": f_bastones,
    "f1125-ej2-b": f_condicional,
    "f1125-ej2-F-ejes": F_ejes,
    "f1125-ej2-F-tramos": F_tramos,
    "f1125-ej2-F": F_escalera,
    "f1125-ej2-F-saltos": F_saltos,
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

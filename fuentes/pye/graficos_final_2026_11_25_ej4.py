"""Gráficos del Final 25/11/2026 de PyE, ejercicio 4 (app/contenido/pye/evaluacion/finales/2026-11-25-final/).

Inciso a: la campana N(100; 4) armada paso a paso (eje → campana → cola del 5 % → corte en 106,58).
Inciso d: la t con 15 grados de libertad paso a paso (campana → cortes ±2,131 → estadístico t = 2,5).
Rellena el <svg> que está dentro de cada <div class="pd-grafico" data-g="NOMBRE"> (el pie no se toca).
Uso, desde la raíz del repo:  python fuentes/pye/graficos_final_2026_11_25_ej4.py
"""
import glob
import re

from scipy import stats

CARPETA = "app/contenido/pye/evaluacion/finales/2026-11-25-final"


def coma(v, dec=2):
    return f"{v:.{dec}f}".replace(".", ",").replace("-", "−")


def svg(aria, cuerpo, alto=250):
    return "\n".join([f'<svg viewBox="0 0 620 {alto}" role="img" aria-label="{aria}" style="max-width:100%;height:auto">']
                     + cuerpo + ["</svg>"])


# ---------------------------------------------------------------- Inciso a: X ~ N(100; 4)

MU, SIG = 100, 4
C, PXS, BASE, PICO = 310, 67.5, 205, 50     # 67,5 px por desvío: de 84 (40 px) a 116 (580 px)
FILA_X, FILA_Z = 224, 242                   # renglones de los rótulos: x arriba, z abajo
Z_CORTE = 1.645
X_CORTE = MU + Z_CORTE * SIG                # 106,58


def x_px(x):
    return C + (x - MU) / SIG * PXS


def y_px(x):
    return BASE - stats.norm.pdf((x - MU) / SIG) / stats.norm.pdf(0) * (BASE - PICO)


def trazo(a, b, pasos=120):
    xs = [a + (b - a) * i / pasos for i in range(pasos + 1)]
    return " ".join(f"L {x_px(x):.1f},{y_px(x):.1f}" for x in xs)


def curva():
    a, b = MU - 4 * SIG, MU + 4 * SIG
    return f'  <path class="campana" d="M {x_px(a):.1f},{y_px(a):.1f} {trazo(a, b)}"/>'


def area(a, b, clase="area"):
    return (f'  <path class="{clase}" d="M {x_px(a):.1f},{BASE} L {x_px(a):.1f},{y_px(a):.1f} '
            f'{trazo(a, b, 80)} L {x_px(b):.1f},{BASE} Z"/>')


def eje(con_numeros):
    """Eje horizontal con una rayita en cada desvío (88 a 112); con_numeros escribe x y z de cada una."""
    s = [f'  <line class="eje" x1="30" y1="{BASE}" x2="595" y2="{BASE}"/>']
    for k in range(-3, 4):
        x = MU + k * SIG
        s.append(f'  <line class="eje" x1="{x_px(x):.1f}" y1="{BASE}" x2="{x_px(x):.1f}" y2="{BASE + 6}"/>')
        if con_numeros:
            s.append(f'  <text class="rotulo" x="{x_px(x):.1f}" y="{FILA_X}" text-anchor="middle">{x}</text>')
            s.append(f'  <text class="rotulo" x="{x_px(x):.1f}" y="{FILA_Z}" text-anchor="middle">{coma(k, 0)}</text>')
    s += [f'  <text class="rotulo" x="62" y="{FILA_X}" text-anchor="middle">x (MB)</text>',
          f'  <text class="rotulo" x="62" y="{FILA_Z}" text-anchor="middle">z</text>']
    return s


def guia_mu():
    return f'  <line class="guia" x1="{C}" y1="{PICO}" x2="{C}" y2="{BASE}"/>'


def media():
    return [f'  <text class="rotulo" x="{C}" y="{FILA_X}" text-anchor="middle">μ = 100</text>',
            f'  <text class="rotulo" x="{C}" y="{FILA_Z}" text-anchor="middle">z = 0</text>']


def a_ejes():
    return svg("Paso 1: el eje horizontal con una marca en cada desvío: 88, 92, 96, 100, 104, 108 y 112 MB, "
               "y debajo su z: de −3 a 3", eje(True))


def a_campana():
    s = [curva()] + eje(True) + [guia_mu()]
    for x in (MU - SIG, MU, MU + SIG):
        s.append(f'  <circle class="punto" cx="{x_px(x):.1f}" cy="{y_px(x):.1f}" r="5"/>')
    yi = y_px(MU + SIG)
    s += [f'  <text class="rotulo" x="{C + 10}" y="{PICO - 2}" text-anchor="start">máximo en 100</text>',
          f'  <text class="rotulo" x="{x_px(MU + SIG) + 10:.1f}" y="{yi - 6:.1f}" text-anchor="start">inflexión en 104</text>',
          f'  <text class="rotulo" x="{x_px(MU - SIG) - 10:.1f}" y="{yi - 6:.1f}" text-anchor="end">inflexión en 96</text>']
    return svg("Paso 2: la campana, con el máximo en 100, los puntos de inflexión en 96 y 104 y la línea "
               "punteada de simetría en 100; en 88 y 112 ya casi toca el eje", s)


def corte(txt_x, txt_z):
    return [f'  <line class="corte" x1="{x_px(X_CORTE):.1f}" y1="{y_px(X_CORTE):.1f}" x2="{x_px(X_CORTE):.1f}" y2="{BASE}"/>',
            f'  <text class="rotulo" x="{x_px(X_CORTE):.1f}" y="{FILA_X}" text-anchor="middle">{txt_x}</text>',
            f'  <text class="rotulo" x="{x_px(X_CORTE):.1f}" y="{FILA_Z}" text-anchor="middle">{txt_z}</text>']


def areas_rotulos():
    return ['  <text class="valor" x="250" y="170" text-anchor="middle">0,95</text>',
            '  <text class="valor" x="520" y="180" text-anchor="middle">0,05</text>']


def a_cola():
    s = [area(X_CORTE, MU + 4 * SIG), curva()] + eje(False) + [guia_mu()] + media()
    s += corte("x = ?", "z = ?") + areas_rotulos()
    return svg("Paso 3: la cola derecha sombreada con área 0,05 y a la izquierda 0,95; el borde todavía no se "
               "conoce: x = ?, entre 104 y 108", s)


def a_final():
    s = [area(X_CORTE, MU + 4 * SIG), curva()] + eje(False) + [guia_mu()] + media()
    s += corte("106,58", "z = 1,645") + areas_rotulos()
    return svg("Paso 4: el corte en 106,58 MB (z = 1,645): a la izquierda queda 0,95 y la cola derecha sombreada, "
               "0,05, son los archivos que superan el límite", s)


# ---------------------------------------------------------------- Inciso d: t con ν = 15

NU, T_CRIT, T_EST = 15, 2.131, 2.5


def campana_t(nombre, etapa=3, rango=4.0):
    """etapa 1: campana y centro; 2: más los cortes y las colas de rechazo; 3: más el estadístico."""
    base, pico, c = 205, 50, 310
    pdf = lambda t: stats.t.pdf(t, NU)
    esc = (base - pico) / pdf(0)
    tx_ = lambda t: c + t * (580 - c) / rango
    ty_ = lambda t: base - pdf(t) * esc
    pts = [(-rango + 2 * rango * i / 96) for i in range(97)]
    d = f"M 40,{base} " + " ".join(f"L {tx_(t):.1f},{ty_(t):.1f}" for t in pts) + f" L 580,{base} Z"
    clip = f"c-{nombre}"
    aria = {1: "Paso 1: la campana t de Student con 15 grados de libertad, con el pico en 0 y una línea punteada "
               "en el centro",
            2: "Paso 2: la campana t con los cortes en ±2,131 y las dos colas sombreadas, de área 0,025 cada una: "
               "la región de rechazo",
            3: "Campana t de Student con 15 grados de libertad; región de rechazo en las dos colas desde ±2,131; "
               "el estadístico t = 2,5 marcado sobre el eje, dentro de la cola derecha"}[etapa]
    s = [f'<svg viewBox="0 0 620 255" role="img" aria-label="{aria}" style="max-width:100%;height:auto">',
         f'  <defs><clipPath id="{clip}"><rect x="40" y="0" width="{tx_(-T_CRIT) - 40:.1f}" height="{base}"/>'
         f'<rect x="{tx_(T_CRIT):.1f}" y="0" width="{580 - tx_(T_CRIT):.1f}" height="{base}"/></clipPath></defs>',
         f'  <path class="campana" d="{d}"/>',
         f'  <path class="area" clip-path="url(#{clip})" d="{d}"/>',
         f'  <line class="eje" x1="30" y1="{base}" x2="595" y2="{base}"/>',
         f'  <line class="guia" x1="{c}" y1="{pico}" x2="{c}" y2="{base}"/>',
         f'  <text class="rotulo" x="{c}" y="228" text-anchor="middle">0</text>']
    if etapa == 1:
        s = [l for l in s if "clip" not in l]     # sin colas sombreadas
        s.append("</svg>")
        return "\n".join(s)
    for v in (-T_CRIT, T_CRIT):
        x = tx_(v)
        tx = x - 62 if v < 0 else x + 62
        s += [f'  <line class="corte" x1="{x:.1f}" y1="{ty_(v):.1f}" x2="{x:.1f}" y2="{base}"/>',
              f'  <text class="rotulo" x="{x:.1f}" y="228" text-anchor="middle">{coma(v, 3)}</text>',
              f'  <text class="valor" x="{tx:.1f}" y="168" text-anchor="middle">rechazo</text>',
              f'  <text class="rotulo" x="{tx:.1f}" y="148" text-anchor="middle">área 0,025</text>']
    s.append(f'  <text class="rotulo" x="{c}" y="28" text-anchor="middle">zona de no rechazo de H₀</text>')
    if etapa == 2:
        s.append("</svg>")
        return "\n".join(s)
    s += [f'  <circle class="punto" cx="{tx_(T_EST):.1f}" cy="{base}" r="5"/>',
          f'  <text class="rotulo" x="{tx_(T_EST):.1f}" y="246" text-anchor="middle">t = 2,5</text>',
          "</svg>"]
    return "\n".join(s)


GRAFICOS = {
    "f1125-ej4-ejes": a_ejes,
    "f1125-ej4-campana": a_campana,
    "f1125-ej4-cola": a_cola,
    "f1125-ej4-a": a_final,
    "f1125-ej4-t1": lambda: campana_t("f1125-ej4-t1", etapa=1),
    "f1125-ej4-t2": lambda: campana_t("f1125-ej4-t2", etapa=2),
    "f1125-ej4-d": lambda: campana_t("f1125-ej4-d"),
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

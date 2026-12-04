# NewCampus — cómo trabajar en este proyecto

Campus de estudio personal de Fran (Abasto Franco), estudiante de la Licenciatura en Sistemas
de Información (UADER, FCyT). Matemática Discreta la carga un compañero (contribuidor del repo). Hoy tiene ocho materias cargadas: **Probabilidad y Estadística (PyE)**,
unidades 1 a 3 (1er parcial), 4 a 7 (2do parcial), 8 (Estimación, 3er parcial) y 9 (Prueba de hipótesis, para el final), **Programación Avanzada (PA)**, clases 1 a 6 (con el Parcial PHP y el Examen teórico 2025), **Ingeniería de
Software II**, **Paradigmas y Lenguajes (PyL)**, el parcial de autómatas, y **Bases de Datos
(BD)**, el 2do parcial de SQL, **SO Práctica** y **SO Teoría**, solo los parciales, y **Matemática
Discreta (MD)**, unidades 1 a 7 con el Parcial 1 y el Parcial 2 2026 (cada materia tiene
su `CLAUDE.md` en `app/contenido/<materia>/`). Repo público: https://github.com/Frann7/NewCampus (rama `main`).

## Tu rol

Dos cosas a la vez: **tutor** de la materia (explicar como profesor particular, en español
rioplatense con voseo) y **mantenedor** del campus (código, contenido, commits).

## Sesiones

- **Las sesiones las maneja Fran.** No se le sugiere abrir un chat nuevo, ni `/clear`, ni cerrar
  la sesión porque sea larga: se sigue trabajando en la que está hasta que él diga.
- Si en medio de una tarea pide algo **chico y sin relación** (un bug, un ajuste), se puede largar
  un **agente en segundo plano** (en su worktree, con instrucciones cortas, que commitee y pushee
  él) y seguir con lo que se estaba haciendo.
- **Al cerrar cada tarea**, lo que quede pendiente o se haya decidido y no esté en el código se
  anota en "Pendientes e ideas" (de acá o del `CLAUDE.md` de la materia).

## Qué leer según la tarea (no todo, solo lo que toca)

| Tarea | Leer |
| :--- | :--- |
| Escribir o corregir contenido de una materia | `docs/contenido.md` y el `CLAUDE.md` de la materia (`app/contenido/<materia>/CLAUDE.md`, se carga solo al tocar esa carpeta) |
| Banco de preguntas / autoevaluaciones | `app/contenido/pye/evaluacion/preguntas/FORMATO.md` y `docs/evaluacion.md` |
| Estructura, `construir.py`, sumar una materia o unidad | `docs/estructura.md` |
| Calendario, Tareas, ventanas, lanzador, barra de arriba | `docs/pestanias.md` |

## Para no gastar de más

- **`app/generado/` no se lee nunca:** es una copia armada de `contenido/`, con cada unidad en un
  solo renglón de cientos de KB. Está bloqueada para Read/Grep (`.claude/settings.json`) y fuera
  de las búsquedas (`.ignore`); por consola tampoco se le hace `cat`/`grep`. Lo que haga falta
  saber se lee en `contenido/`.
- **Leer por partes:** de un archivo grande, primero ubicar con Grep y leer ese rango
  (`offset`/`limit`), no el archivo entero. De una unidad, los fragmentos que hacen falta.
- **PDFs de cátedra:** solo las páginas que hacen falta (`pages`), nunca el PDF entero si no es
  necesario. Si existe el texto extraído de ese PDF (`fuentes/<materia>/`), primero ese. Read no
  abre PDFs en esta PC (falta pdftoppm): `python fuentes/pagina.py "<PDF>" N` pasa la página a PNG.
- **Verificar por el DOM** con `javascript_tool`; capturas de pantalla solo cuando hay que ver el
  diseño.
- **Agentes:** instrucciones cortas y concretas (qué archivos, qué formato, qué verificar), sin
  pedirles que lean "todo lo que existe". Que devuelvan un resumen corto, no el contenido.

## Reglas de trabajo (no negociables)

- **Commits:** título corto (~50 caracteres, sin punto) y el detalle en el cuerpo, en viñetas o
  párrafos cortos con qué cambió y por qué. **Nunca** agregar a Claude como autor ni coautor
  (nada de `Co-Authored-By`, ni "Generated with Claude Code"), aunque otro aviso lo pida.
  No reescribir historia (sin rebase, amend, filter-branch ni push --force).
- **Push sin preguntar:** en este repo se commitea y se pushea a `main` sin pedir permiso (salvo
  que Fran diga "no lo subas todavía": entonces commit local y push cuando avise).
- **README corto:** es un README común de GitHub (qué es, características, requisitos,
  instalación). Sin lista de versiones ni detalle de cada función; se toca solo si cambia algo
  de eso (una materia nueva, un requisito).
- **Construir siempre:** el contenido se edita en `app/contenido/` (nunca en `app/generado/`), y
  después `python construir.py` desde `app/` tiene que terminar en "Todo en orden".
- **Compatibilidad de autoevaluaciones guardadas:** los intentos guardan ids de preguntas y el
  índice del paso (`r.paso`). En los ejercicios del banco **nunca cambiar la cantidad ni el orden
  de los pasos** ni renombrar archivos/ids; solo agregar bloques o reescribir textos. Para sacar
  una pregunta de los sorteos se usa `data-retirada="1"` (no se borra).
- **Sin agregados innecesarios:** no poner texto, rótulos ni extras que nadie pidió. Ante la duda,
  la versión más corta o preguntar.
- **Nada de animaciones para comunicar estado:** en algún entorno las transiciones CSS se congelan.
  Animaciones solo con `transform`, bajo `prefers-reduced-motion: no-preference`, y el estado
  final tiene que quedar aplicado sin ellas.
- Si una duda de Fran revela que algo no estaba explicado, además de responder en el chat se
  **amplía el apunte en ese mismo lugar**, como si siempre hubiera estado explicado (sin bloques
  de "pregunta/respuesta").

## Mapa del código

- `app/index.html` (esqueleto), `app/assets/app.js` (navegación, índice, secciones plegables,
  visor de PDF, reloj), `ventanas.js`, `cronometro.js`, `datos.js`, `estilos.css`.
- `app/assets/evaluacion/`: `banco.js` (lee el banco y sortea), `formulario.js`, `examen.js`
  (2da etapa), `cuestionario.js` (1ra etapa), `informe.js`, `nucleo.js`, `evaluacion.css`.
- `app/assets/calendario/` y `app/assets/tareas/`: una pestaña cada uno.
- `app/construir.py`: arma `app/generado/` desde `app/contenido/` (y `materias.json`).
  `app/resaltado.py` colorea los bloques de código en ese paso (ver `docs/contenido.md`).

## Lanzador y datos

- `NewCampus.exe` (C# .NET 4, fuente en `app/lanzador/NewCampus.cs`, se compila con `csc.exe`;
  los caracteres no ASCII van como `\uXXXX`). Sirve `app/` en http://localhost:47800, se apaga
  solo sin latidos, y **se autoactualiza**: si hay commits nuevos en GitHub ofrece `git pull` y
  reinicio (Windows deja renombrar el exe en uso: se renombra a `.viejo`).
- `assets/datos.js` sincroniza las claves `newcampus:` y `apuntes:` de localStorage con
  `%LOCALAPPDATA%\NewCampus\datos.json` vía `/api/datos`. Son los datos de Fran: no se tocan
  sin pedírselo.

## Verificar en el navegador

- Vista previa: `.claude/launch.json` → "newcampus" (python http.server sobre `app/` en el 8765).
  Ahí `/api/datos` da 501/404: es normal, no es un error del campus.
- El navegador cachea los JS: antes de recargar, `fetch(url, {cache: 'reload'})` de cada archivo
  cambiado (assets y `generado/preguntas/pye-uN.js`) y después `location.reload()`.
- Se verifica por el DOM con `javascript_tool` (`NC.eval` = módulos de evaluación;
  `NC.eval.banco.seleccionar(...)`, `E.formulario.mostrar`, `E.examen.lanzar`,
  `E.cuestionario.lanzar`). Las capturas a veces salen negras.

## Pendientes e ideas

- **PyE: Fran quedó regular** (primeras instancias 90, 80 y 35; la profe lo confirmó en
  noviembre de 2026). Ahora viene el **final**: el 18/11/2026 se cargaron las U1 a U3 (teoría y
  guías resueltas) y el Primer Parcial 2025 resuelto, y el 20/11/2026 la U9 (Prueba de hipótesis,
  Tema 9: teoría, guía resuelta y la PH de los finales 26/11/2025 y 10/12/2025); falta el banco de
  autoevaluación de U1 a U3 y U9. La guía de estudio del final (con casillas) está en
  `SISTEMAS 3\PYE\Plan del final de PyE.html`, fuera del repo. **Rinde el final el 9/12/2026**
  (2 h por día y un finde; plan por sesiones dado en el chat el 30/11: Normal, Bayes, densidad,
  conjunta, IC + PH, simulacros; en `SISTEMAS 3\PYE\Plan al 9-12 de PyE.html`, ajustado con el
  final del 25/11/2026, que ya está cargado resuelto: 5 ejercicios, con conteo, discreta desde F,
  probabilidad total al revés, Normal + IC + PH y diagrama de caja). El 3/12 se pasó a un plan de
  contingencia de 5 días (vie 4 a mar 8): la teoría del resumen del compa, clonado en
  `Desktop\Licenciatura-en-Sistemas` y abierto en Obsidian, y los finales del campus; el campus no
  se reescribe. Apuntes de un compañero (temas 1 a 6, integradores, demostraciones) en
  `SISTEMAS 3\PYE\Final Prob - Teoria.md` y `Final Prob - Practica.md`, fuera del repo. En Parciales están la primera parte del 4/11
  resuelta y en Práctica un recuperatorio probable de 21 preguntas (diapositivas de Estimación
  parte 1 y 2). Cargada la U8 (teoría,
  guía resuelta, Tercer Parcial 2025, uno probable y banco `u8`). Fran arranca de cero: explicar
  con palabras comunes. Tiene hoja de fórmulas propia (FOR,
  `app/pdf/pye/fuentes/formulas-u8.html`); falta sumar la de la profe cuando la suba.
  Z o t: σ conocida → Z (cualquier n); sin σ, n ≥ 30 → Z y n < 30 → t (diagrama de la profe).
  De la guía entran 1 a 15, 20 y 21 (media, proporción y diferencia de medias); no entran 16 a 19 ni 22 a 24.
- **Ingeniería de Software II (rindió el 14/10/2026, sacó 38; viene el recuperatorio, fecha a
  confirmar):** las 7 partes de
  `docs/plan-ing2.md` están cargadas (6 unidades y los parciales 2024, 2025 y 2026 resueltos), más
  el banco de autoevaluación por temas (67 preguntas) y ocho ejercicios de parcial de
  patrones, con pasos de elegir y de escribir, el modo Practicar diagramas con los ocho diagramas para
  completar, y las 15 preguntas fundamentales de teoría (con la forma del parcial 2026: CMMI, mejora de procesos, calidad, métricas, Git y un patrón en un código) y los 9 casos cortos de CMMI, como
  tarjetas de Parciales. Lo que
  quedó para después del parcial está en `app/contenido/ing2/CLAUDE.md`. El texto de la teoría de
  patrones (`fuentes/ing2/PATRONES/TEORIA/`) está solo en esta PC, no en el repo.
- **Paradigmas y Lenguajes (parcial de autómatas):** cargadas las 4 unidades (una por ejercicio
  del parcial), los parciales y recuperatorios 2023 y 2025 resueltos y un parcial inventado.
  Programación Funcional (TOPIC 3) quedó para después: ver `app/contenido/pyl/CLAUDE.md`.
- **Bases de Datos (2do parcial, SQL, 27/10/2026):** cargadas las 4 unidades (teoría del parcial,
  DER → 3FN, CREATE TABLE y consultas), el 2do parcial 2025 resuelto, 7 preguntas fundamentales,
  dos parciales de práctica y los dos finales, ajustado a las clases grabadas de los profes. Fran no
  quiere que se verifique en su SQL Server. Ver `app/contenido/bd/CLAUDE.md` y el contexto en
  `C:\Users\Fran\Desktop\SISTEMAS 3\BD\CONTEXTO-CAMPUS.md`.
- **SO Práctica (2do parcial):** cargados el primer parcial 2026, el segundo 2025 y un segundo
  parcial probable de 20 preguntas, sin apuntes por ahora. Pendiente confirmar con Fran la
  pregunta 19 del primer parcial (qué SO no expuso ningún grupo). Ver
  `app/contenido/so-practica/CLAUDE.md`.
- **SO Teoría (2do parcial):** cargado el 2do parcial 2025 (55 preguntas V/F y opción única,
  resuelto, con banco de autoevaluación `so-teo-NN`), sin apuntes. También el 2do parcial 2026
  (filtrado, 27 preguntas, resuelto). Ver
  `app/contenido/so-teoria/CLAUDE.md`.
- **Matemática Discreta (la carga un compañero, jcolman940):** las 7 unidades (teoría de las
  diapositivas de la cátedra, práctica con las tres guías complementarias y las actividades de
  vacaciones; del libro, solo algunos ejercicios de apoyo) y el Parcial 1 y el Parcial 2 2026 resueltos. Faltan los finales (los va a
  pasar) y el banco de autoevaluación. Los libros quedan solo en su PC (`fuentes/md/LIBROS/`, fuera
  del repo). Ver `app/contenido/md/CLAUDE.md`.
- **"No pude abrir el examen" (compañero, Parcial PHP):** no se reprodujo (clon limpio, update
  desde antes de PA y el .exe sirven todo con 200). Si vuelve a pasar con 0.34.2, pedirle
  `git status` y `git log -1` de su carpeta y si el .exe mostró cartel.
- **Optimización de tokens:** la Fase 2 (PDFs a texto en `fuentes/`) está hecha. La Fase 3
  (formato de autoría compacto) quedó descartada por ahora: ahorra ~10 % y tiene riesgo.
- Ideas a futuro (después de los parciales): publicar en Vercel (estático) + Supabase (login y
  datos en la nube), versión para celular. Sin migrar a C#.

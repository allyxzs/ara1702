<p align="center"><img src="assets/demo.gif" alt="Demo de ARA 1702" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1702" width="120"></p>

# ARA 1702 — Rastreador de Momento del Partido

**Registra las ocasiones, mira cómo se inclina el partido — oscilaciones y puntos de inflexión solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1702/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1702 registra los eventos de un partido — goles, ocasiones claras, ocasiones, tiros, paradas y tramos de presión — y los convierte en una **ola de momento**: positiva cuando el local manda, negativa cuando manda el visitante. De esa ola deriva el marcador, las ocasiones de cada lado, la cuota de momento de cada equipo, las **oscilaciones** (la ola cruzando el cero), los **puntos de inflexión** (eventos que revierten una ola ya inclinada o la mueven 3+ de golpe) y los **tramos de dominio**.

Cada evento tiene un peso para su equipo (gol 5, ocasión clara 3, ocasión 2, parada 1,5, tiro 1, presión 0,5) que decae exponencialmente con una constante de tiempo de 12 minutos: los eventos recientes inclinan más la ola que los antiguos. La ola se muestrea cada 5 minutos.

- Gráfico de ola de momento con barras ámbar sobre la línea (local) y barras celestes debajo (visitante), marcadores de eventos clicables y rombos en los puntos de inflexión
- Control de minuto: desliza por el partido y lee el momento y quién manda
- Franja de marcador con barra de cuota de momento, registro de eventos, tarjetas de indicadores y píldoras de tramos de dominio
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1702](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutarlo

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1702 demo
./bin/ara1702 track exemplo/partida.json
./bin/ara1702 grafico assets/grafico.svg
./bin/ara1702 serve   # http://127.0.0.1:17020
make check
```

La CLI también acepta `--lang en|pt|es` en `demo` y `track`, y `--version`.

## Demo determinista

Partido ficticio, fecha de referencia fija 2026-12-18, totalmente sin conexión:

```text
ARA 1702 — Rastreador de Momento del Partido (demo, 2026-12-18)
Amber FC 2–1 Harbor United
-   4' Harbor United   pressure    Harbor press high from kickoff
-  23' Amber FC        goal        Amber break the deadlock
-  41' Harbor United   goal        Equalizer before the break
-  74' Amber FC        goal        Amber retake the lead
ocasiones: Amber FC 4 · Harbor United 6 | cuota de momento: 53.8%–46.2% | oscilaciones: 7 | puntos de inflexión: 7 | pico +5.24 al 75' | momento final +0.49
```

## Ejemplo de entrada

Ver [`exemplo/partida.json`](exemplo/partida.json): `{"home": "...", "away": "...", "events": [{"minute": 23, "team": "home", "type": "goal", "note": "..."}]}`. Tipos de evento: `goal`, `big_chance`, `chance`, `shot`, `save`, `pressure`. Minutos de 0 a 130.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1702","porta":17020}` |
| GET | `/api/demo` | análisis determinista de la demo (serie, oscilaciones, puntos de inflexión, tramos) |
| POST | `/api/track` | analiza `{"home": "...", "away": "...", "events": [...]}` |

## Pruebas

```bash
make test
make check   # build + pruebas + diff byte a byte del gráfico + demo + ejemplo
```

Las pruebas cubren los números de la demo, el decaimiento del momento, errores de validación, el determinismo del gráfico, la página trilingüe (mismo conjunto de claves i18n en EN/PT/ES, selector, preferencia guardada) y que los tres README existen y se enlazan.

## Privacidad

Funciona solo en `127.0.0.1:17020`, sin conexión, sin telemetría, sin CDN y sin nube. Los datos de tu partido nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

El momento aquí es una suma simple, ponderada y con decaimiento, de los eventos que **tú** registras — una lente narrativa para leer el partido, no una estadística oficial, no un modelo de predicción ni un consejo de apuestas. Pesos distintos dibujarían otra ola; los equipos y eventos de la demo son ficticios.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).

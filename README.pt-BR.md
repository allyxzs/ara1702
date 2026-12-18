<p align="center"><img src="assets/demo.gif" alt="Demo do ARA 1702" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1702" width="120"></p>

# ARA 1702 — Rastreador de Momentum da Partida

**Registre as chances, veja a partida pender — oscilações e pontos de virada só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1702/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1702 registra os eventos de uma partida — gols, chances claras, chances, chutes, defesas e trechos de pressão — e os transforma numa **onda de momentum**: positiva quando o mandante está por cima, negativa quando o visitante está. Dessa onda ele deriva o placar, as chances de cada lado, a fatia do momentum de cada time, as **oscilações** (a onda cruzando o zero), os **pontos de virada** (eventos que revertem uma onda já pendida ou a movem 3+ de uma vez) e os **trechos de domínio**.

Cada evento tem um peso para o seu time (gol 5, chance clara 3, chance 2, defesa 1,5, chute 1, pressão 0,5) que decai exponencialmente com constante de tempo de 12 minutos: eventos recentes pendem mais a onda que os antigos. A onda é amostrada a cada 5 minutos.

- Gráfico de onda de momentum com barras âmbar acima da linha (mandante) e barras céu abaixo (visitante), marcadores de eventos clicáveis e losangos nos pontos de virada
- Controle de minuto: arraste pela partida e leia o momentum e quem está por cima
- Faixa de placar com barra de fatia do momentum, registro de eventos, cartões de indicadores e pílulas de trechos de domínio
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1702](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1702 demo
./bin/ara1702 track exemplo/partida.json
./bin/ara1702 grafico assets/grafico.svg
./bin/ara1702 serve   # http://127.0.0.1:17020
make check
```

A CLI também aceita `--lang en|pt|es` em `demo` e `track`, e `--version`.

## Demo determinística

Partida fictícia, data de referência fixa 2026-12-18, totalmente offline:

```text
ARA 1702 — Rastreador de Momentum da Partida (demo, 2026-12-18)
Amber FC 2–1 Harbor United
-   4' Harbor United   pressure    Harbor press high from kickoff
-  23' Amber FC        goal        Amber break the deadlock
-  41' Harbor United   goal        Equalizer before the break
-  74' Amber FC        goal        Amber retake the lead
chances: Amber FC 4 · Harbor United 6 | fatia do momentum: 53.8%–46.2% | oscilações: 7 | pontos de virada: 7 | pico +5.24 aos 75' | momentum final +0.49
```

## Exemplo de entrada

Veja [`exemplo/partida.json`](exemplo/partida.json): `{"home": "...", "away": "...", "events": [{"minute": 23, "team": "home", "type": "goal", "note": "..."}]}`. Tipos de evento: `goal`, `big_chance`, `chance`, `shot`, `save`, `pressure`. Minutos de 0 a 130.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1702","porta":17020}` |
| GET | `/api/demo` | análise determinística da demo (série, oscilações, pontos de virada, trechos) |
| POST | `/api/track` | analisa `{"home": "...", "away": "...", "events": [...]}` |

## Testes

```bash
make test
make check   # build + testes + diff byte a byte do gráfico + demo + exemplo
```

Os testes cobrem os números da demo, o decaimento do momentum, erros de validação, o determinismo do gráfico, a página trilíngue (mesmo conjunto de chaves i18n em EN/PT/ES, seletor, preferência salva) e que os três READMEs existem e se linkam.

## Privacidade

Roda só em `127.0.0.1:17020`, offline, sem telemetria, sem CDN e sem nuvem. Os dados da sua partida nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

O momentum aqui é uma soma simples, ponderada e com decaimento, dos eventos que **você** registra — uma lente de narrativa para ler a partida, não estatística oficial, não modelo de previsão e não dica de aposta. Pesos diferentes desenhariam outra onda; os times e eventos da demo são fictícios.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).

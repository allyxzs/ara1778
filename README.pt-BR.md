# ARA 1778 — Registro de Técnica de Levantamento de Peso

[English](README.md) · **Português** · [Español](README.es.md)

![ARA 1778 demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1778 logo">

> Notas técnicas offline: comandos, ângulos de câmera e cargas — nenhum vídeo sai da sua máquina.

Local e privado: roda só em `127.0.0.1:17780`, apenas biblioteca padrão, zero dependências, sem telemetria, nada sai da sua máquina. A interface e esta documentação são trilíngues — inglês principal, com português e espanhol (seletor na página, preferência salva localmente).

## O que faz

- Volume por levantamento (carga × reps × séries), 1RM estimado de Epley e desvio do ângulo de câmera vs alvo.
- Frequência dos comandos no registro, para correções recorrentes aparecerem em vez de notas soltas.
- Alertas para RPE quase máximo e ângulos fora do alvo.

![ARA 1778 print](assets/print.png)

![ARA 1778 chart](assets/grafico.svg)

## Demo

```console
$ ./bin/ara1778 demo
ARA 1778 — Weightlifting Technique Video Log (demo, fixed offline data)
total_volume: 3900 kg
best_e1rm: 163.3 kg
avg_rpe: 8.0
top_cue: hips through
- Snatch | 960 kg | 88.0 kg | 3°
- Clean & jerk | 840 kg | 112.0 kg | 2°
- Back squat | 2100 kg | 163.3 kg | 0°
```

## Como rodar

```console
./bin/ara1778 serve
./bin/ara1778 analyze exemplo/treino.json
./bin/ara1778 grafico assets/grafico.svg
```

Depois abra http://127.0.0.1:17780 — inglês por padrão, seletor EN/PT/ES no topo.

## API

`GET /api/health` → `{"ok":true,"agente":"ara1778","porta":17780}` · `GET /api/demo` → resultado da demo · `POST /api/analyze` com o JSON de `exemplo/treino.json` → cartões, linhas e códigos de alerta.

## Testes

`make check` roda a suíte de testes (núcleo, API HTTP, dicionários trilíngues da página e links dos READMEs), confere `assets/grafico.svg` byte a byte contra o comando `grafico` e roda a demo e o comando principal no arquivo de exemplo.

## Privacidade

Sem contas, sem nuvem, sem requisições externas. Sua entrada fica na página/CLI nesta máquina; a única preferência salva é o idioma da interface em `localStorage`.

## Limites honestos

Isto é um caderno offline, não análise de vídeo: ele nunca abre seus vídeos, e ângulo/RPE são o que você digitou. O 1RM estimado é uma fórmula, não um máximo testado. Não substitui treinador qualificado nem profissional de saúde — procure orientação profissional em caso de dor, lesão ou decisões de programação.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).

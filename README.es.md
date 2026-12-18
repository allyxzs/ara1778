# ARA 1778 — Registro de Técnica de Halterofilia

[English](README.md) · [Português](README.pt-BR.md) · **Español**

![ARA 1778 demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1778 logo">

> Notas técnicas sin conexión: consignas, ángulos de cámara y cargas — ningún vídeo sale de tu máquina.

Local y privado: corre solo en `127.0.0.1:17780`, solo biblioteca estándar, cero dependencias, sin telemetría, nada sale de tu máquina. La interfaz y esta documentación son trilingües — inglés principal, con portugués y español (selector en la página, preferencia guardada localmente).

## Qué hace

- Volumen por levantamiento (carga × reps × series), 1RM estimado de Epley y desviación del ángulo vs objetivo.
- Frecuencia de consignas en el registro, para que las correcciones recurrentes se vean.
- Alertas por RPE casi máximo y ángulos fuera del objetivo.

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

## Cómo ejecutarlo

```console
./bin/ara1778 serve
./bin/ara1778 analyze exemplo/treino.json
./bin/ara1778 grafico assets/grafico.svg
```

Luego abre http://127.0.0.1:17780 — inglés por defecto, selector EN/PT/ES en el encabezado.

## API

`GET /api/health` → `{"ok":true,"agente":"ara1778","porta":17780}` · `GET /api/demo` → resultado de la demo · `POST /api/analyze` con el JSON de `exemplo/treino.json` → tarjetas, filas y códigos de alerta.

## Pruebas

`make check` ejecuta la suite de pruebas (núcleo, API HTTP, diccionarios trilingües de la página y enlaces de los README), verifica `assets/grafico.svg` byte a byte contra el comando `grafico` y corre la demo y el comando principal sobre el archivo de ejemplo.

## Privacidad

Sin cuentas, sin nube, sin peticiones externas. Tu entrada queda en la página/CLI de esta máquina; la única preferencia guardada es el idioma de la interfaz en `localStorage`.

## Límites honestos

Esto es un cuaderno sin conexión, no análisis de vídeo: nunca abre tus vídeos, y ángulo/RPE son lo que escribiste. El 1RM estimado es una fórmula, no un máximo probado. No reemplaza a un entrenador cualificado ni a un profesional de salud — busca orientación profesional ante dolor, lesión o decisiones de programación.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).

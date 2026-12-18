# ARA 1778 — Weightlifting Technique Video Log

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

![ARA 1778 demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1778 logo">

> Offline technique notes: cues, camera angles and loads — no video leaves your machine.

Local and private: it runs only on `127.0.0.1:17780`, standard library only, zero dependencies, no telemetry, nothing leaves your machine. The interface and this documentation are trilingual — English first, with Portuguese and Spanish (selector in the page, preference saved locally).

## What it does

- Per-lift volume (load × reps × sets), Epley estimated 1RM and camera-angle deviation from your target.
- Cue frequency across the log, so recurring fixes surface instead of living in scattered notes.
- Warnings for near-maximal RPE entries and off-target camera angles.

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

## Run it

```console
./bin/ara1778 serve
./bin/ara1778 analyze exemplo/treino.json
./bin/ara1778 grafico assets/grafico.svg
```

Then open http://127.0.0.1:17780 — English by default, EN/PT/ES selector in the header.

## API

`GET /api/health` → `{"ok":true,"agente":"ara1778","porta":17780}` · `GET /api/demo` → demo result · `POST /api/analyze` with the JSON shape from `exemplo/treino.json` → cards, rows and warning codes.

## Tests

`make check` runs the test suite (core math, HTTP API, trilingual page dictionaries and README links), verifies `assets/grafico.svg` byte-for-byte against the `grafico` command, and runs the demo plus the main command on the example file.

## Privacy

No accounts, no cloud, no external requests. Your input stays in the page/CLI on this machine; the only stored preference is the interface language in `localStorage`.

## Honest limits

This is an offline notebook, not video analysis: it never opens your videos, and angle/RPE values are whatever you typed. Estimated 1RM is a formula, not a tested max. It does not replace a qualified coach or medical professional — seek professional guidance for pain, injury or programming decisions.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).

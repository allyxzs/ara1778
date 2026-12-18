"""Core math: volume, Epley estimated 1RM, camera-angle deviation, cue counts."""
from collections import Counter


def volume_kg(load_kg, reps, sets):
    return load_kg * reps * sets


def epley_1rm(load_kg, reps):
    """Epley estimate; a formula, not a tested max."""
    return load_kg * (1 + reps / 30)


DEMO = {
    "entries": [
        {"lift": "Snatch", "load_kg": 80, "reps": 3, "sets": 4, "angle_deg": 42,
         "target_deg": 45, "rpe": 8, "cues": ["hips through", "patient pull"]},
        {"lift": "Clean & jerk", "load_kg": 105, "reps": 2, "sets": 4, "angle_deg": 47,
         "target_deg": 45, "rpe": 8.5, "cues": ["hips through", "tall chest"]},
        {"lift": "Back squat", "load_kg": 140, "reps": 5, "sets": 3, "angle_deg": 90,
         "target_deg": 90, "rpe": 7.5, "cues": ["brace"]},
    ]
}


def analyze(data):
    entries = (data or {}).get("entries")
    if not entries:
        raise ValueError("entries must not be empty")
    rows, warnings = [], []
    total_volume = 0.0
    best_e1rm = 0.0
    rpe_sum = 0.0
    cues = Counter()
    for i, e in enumerate(entries):
        try:
            load = float(e["load_kg"]); reps = int(e["reps"]); sets = int(e["sets"])
            angle = float(e["angle_deg"]); target = float(e.get("target_deg", 45))
            rpe = float(e.get("rpe", 0))
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"entry {i}: missing or invalid numeric field") from exc
        if load <= 0 or reps <= 0 or sets <= 0:
            raise ValueError(f"entry {i}: load_kg, reps and sets must be positive")
        if not 0 <= rpe <= 10:
            raise ValueError(f"entry {i}: rpe must be 0-10")
        vol = volume_kg(load, reps, sets)
        e1rm = epley_1rm(load, reps)
        dev = abs(angle - target)
        total_volume += vol
        best_e1rm = max(best_e1rm, e1rm)
        rpe_sum += rpe
        for cue in e.get("cues") or []:
            cues[str(cue)] += 1
        if rpe >= 9.5 and "rpe_high" not in warnings:
            warnings.append("rpe_high")
        if dev > 10 and "angle_dev" not in warnings:
            warnings.append("angle_dev")
        rows.append({"label": str(e.get("lift") or f"Lift {i+1}"),
                     "cells": [f"{vol:.0f} kg", f"{e1rm:.1f} kg", f"{dev:.0f}°"]})
    top_cue = cues.most_common(1)[0][0] if cues else "—"
    return {
        "cards": [
            {"k": "total_volume", "v": f"{total_volume:.0f} kg"},
            {"k": "best_e1rm", "v": f"{best_e1rm:.1f} kg"},
            {"k": "avg_rpe", "v": f"{rpe_sum / len(entries):.1f}"},
            {"k": "top_cue", "v": top_cue},
        ],
        "rows": rows,
        "warnings": warnings,
    }


def demo_series():
    labels = ["Snatch", "Clean & jerk", "Back squat"]
    values = [round(volume_kg(e["load_kg"], e["reps"], e["sets"]), 1) for e in DEMO["entries"]]
    return labels, values

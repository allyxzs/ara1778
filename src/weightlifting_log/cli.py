import json
import os
import sys

from . import __version__
from .core import DEMO, analyze, demo_series
from .server import serve


def grafico_svg():
    labels, values = demo_series()
    mx = max(values)
    step = 560 // len(values)
    bars = []
    for i, (lb, v) in enumerate(zip(labels, values)):
        h = 190 * v / mx
        x = 70 + i * step
        w = min(84, step - 18)
        fill = "#22d3ee" if i % 2 == 0 else "#818cf8"
        bars.append(f'<rect x="{x}" y="{250-h:.1f}" width="{w}" height="{h:.1f}" rx="8" fill="{fill}"/>')
        bars.append(f'<text x="{x+w//2}" y="{242-h:.0f}" text-anchor="middle" font-size="15" fill="#eef4f7">{v:g}</text>')
        bars.append(f'<text x="{x+w//2}" y="274" text-anchor="middle" font-size="13" fill="#b9c6cf">{lb}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 300">'
            '<rect width="700" height="300" fill="#03141a"/>'
            '<text x="34" y="38" font-family="sans-serif" font-size="19" font-weight="bold" '
            'fill="#f4f6f8">Volume per lift (kg)</text>' + "".join(bars) + "</svg>\n")


def print_result(res):
    for c in res["cards"]:
        print(f"{c['k']}: {c['v']}")
    for r in res["rows"]:
        print("- " + r["label"] + " | " + " | ".join(r["cells"]))
    for w in res["warnings"]:
        print(f"warning: {w}")


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    filtered, skip = [], False
    for i, x in enumerate(args):
        if skip:
            skip = False
            continue
        if x == "--lang":
            skip = True
            continue
        filtered.append(x)
    if not filtered:
        print("usage: ara1778 demo|analyze <file.json>|grafico [path]|serve|--version [--lang en|pt|es]")
        return 2
    cmd = filtered[0]
    try:
        if cmd in ("--version", "version"):
            print(f"ara1778 {__version__}")
        elif cmd == "demo":
            print("ARA 1778 — Weightlifting Technique Video Log (demo, fixed offline data)")
            print_result(analyze(DEMO))
        elif cmd == "analyze":
            if len(filtered) < 2:
                print("usage: ara1778 analyze <file.json>", file=sys.stderr)
                return 2
            with open(filtered[1], encoding="utf-8") as f:
                print_result(analyze(json.load(f)))
        elif cmd == "grafico":
            out = filtered[1] if len(filtered) > 1 else os.path.join("assets", "grafico.svg")
            with open(out, "w", encoding="utf-8") as f:
                f.write(grafico_svg())
            print("wrote", out)
        elif cmd == "serve":
            serve()
        else:
            print("unknown command:", cmd, file=sys.stderr)
            return 2
    except (ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0

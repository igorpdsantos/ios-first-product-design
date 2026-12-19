#!/usr/bin/env python3
"""Contrato de preservação do redesign.
Uso: preserve.py snapshot SAIDA.json CAMINHO...   (antes)
     preserve.py compare  SAIDA.json CAMINHO...   (depois; sai com 1 se algo sumiu)"""
import json
import pathlib
import re
import sys

from lint_ui import files, strip_comments

PATTERNS = {
    "link": r"\bhref=[\"'{`]+([^\"'`}]+)|router\.(?:push|replace|navigate)\(\s*[\"'`]([^\"'`]+)",
    "campo": r"<(?:input|select|textarea)\b[^>]*?\bname=[\"']([^\"']+)",
    "handler": r"\bon(?:Click|Press|Submit|Change|ChangeText|LongPress)=\{\s*([A-Za-z_][\w.]*)\s*\}",
    "testid": r"(?:data-testid|testID)=[\"'{`]+([^\"'`}]+)",
    "evento": r"\b(?:track|logEvent|capture|trackEvent)\(\s*[\"'`]([^\"'`]+)",
    "action": r"\b(?:action|formAction)=\{\s*([A-Za-z_]\w*)",
}

def inventory(paths):
    out = {k: set() for k in (*PATTERNS, "rota")}
    for f in files(paths):
        if re.match(r"(page|layout|route|_layout|index)\.[jt]sx?$", f.name) or "app" in f.parts:
            if "app" in f.parts and f.suffix in (".tsx", ".jsx", ".ts", ".js"):
                out["rota"].add("/".join(f.parts[f.parts.index("app"):]))
        text = strip_comments(f.read_text(errors="replace"))
        for kind, rx in PATTERNS.items():
            for m in re.finditer(rx, text):
                out[kind].add(next(g for g in m.groups() if g))
    return {k: sorted(v) for k, v in out.items()}

def main(args):
    if len(args) < 3 or args[0] not in ("snapshot", "compare"):
        raise SystemExit(__doc__)
    cmd, store, paths = args[0], pathlib.Path(args[1]), args[2:]
    now = inventory(paths)
    if cmd == "snapshot":
        store.parent.mkdir(parents=True, exist_ok=True)
        store.write_text(json.dumps(now, ensure_ascii=False, indent=1))
        print("registrado:", ", ".join(f"{len(v)} {k}" for k, v in now.items()))
        return 0
    before = json.loads(store.read_text())
    lost = [(k, x) for k, v in before.items() for x in v if x not in now.get(k, [])]
    for k, x in lost:
        print(f"SUMIU {k}: {x}")
    print(f"{len(lost)} item(ns) a restaurar ou justificar")
    return 1 if lost else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

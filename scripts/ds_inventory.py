#!/usr/bin/env python3
"""Inventário do design system: o que já existe. Rodar ANTES de criar qualquer coisa.
Uso: ds_inventory.py RAIZ_DO_PROJETO"""
import pathlib
import re
import sys

from lint_ui import TOKEN_DIR, TOKEN_FILE, files, strip_comments

def main(args):
    if len(args) != 1:
        raise SystemExit(__doc__)
    root = pathlib.Path(args[0])
    comps, tokens, content = [], {}, set()
    for f in files([root]):
        text = strip_comments(f.read_text(errors="replace"))
        rel = f.relative_to(root)
        if TOKEN_FILE.match(f.name) or set(rel.parts[:-1]) & TOKEN_DIR:
            found = re.findall(r"(--[\w-]+)\s*:", text) + re.findall(r"^\s{0,6}([A-Za-z_]\w*)\s*:", text, re.M)
            tokens[str(rel)] = list(dict.fromkeys(found))
        if re.match(r"(content|messages|copy|strings)\b", f.name) or {"content", "messages", "locales", "i18n"} & set(rel.parts[:-1]):
            content.add(str(rel))
        if f.suffix in (".tsx", ".jsx"):
            for m in re.finditer(r"export\s+(?:default\s+)?(?:async\s+)?(?:function|const)\s+([A-Z]\w*[a-z]\w*)\s*(?:=\s*)?(?:\(\s*\{([^}]*)\})?", text):
                props = [p.split(":")[0].split("=")[0].strip() for p in (m[2] or "").split(",")]
                comps.append((m[1], ", ".join(p for p in props if p), str(rel)))
    print(f"## Componentes ({len(comps)})")
    for name, props, path in sorted(comps):
        print(f"- {name}({props}) — {path}")
    print("\n## Tokens")
    for path, names in tokens.items():
        print(f"- {path}: {', '.join(names[:60])}{' …' if len(names) > 60 else ''}")
    if not tokens:
        print("- NENHUM arquivo de tokens: criar a fundação antes de desenhar")
    print("\n## Conteúdo/i18n")
    print("\n".join(f"- {c}" for c in sorted(content)) or "- NENHUM: criar antes de escrever texto de interface")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

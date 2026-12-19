#!/usr/bin/env python3
"""Lint estático de interface e de design system (web e React Native). Só lê os arquivos analisados.
Uso: lint_ui.py [--json] [--baseline B.json | --save-baseline B.json] CAMINHO [CAMINHO ...]
--save-baseline registra o que já existe; --baseline acusa só o que é novo (projeto legado).
ERRO: corrigir. AVISO: corrigir ou justificar. Sai com 1 se houver ERRO.
Dispensa, na mesma linha ou na anterior:  ui-lint-ignore <id>: <motivo>"""
import json
import pathlib
import re
import sys

EXT = {".tsx", ".ts", ".jsx", ".js", ".css", ".scss", ".html"}
SKIP = {"node_modules", ".next", ".expo", "dist", ".git", "Pods", "vendor", "__tests__"}
SKIP_AT_ROOT = {"android", "ios", "build", "out", "coverage"}  # só ao lado de um package.json
TOKEN_FILE = re.compile(r"^(globals|theme|tokens|colou?rs|tailwind\.config)\b", re.I)
# onde valores e textos PODEM morar
TOKEN_DIR = {"tokens", "theme"}
DATA_DIR = TOKEN_DIR | {"content", "messages", "locales", "i18n", "copy", "strings", "config", "constants"}
DATA_FILE = re.compile(r"^(content|messages|copy|strings|config|constants|i18n)\b|\.(test|spec|stories)\.", re.I)
NOT_UNIQUE = {"Page", "Layout", "Loading", "Error", "NotFound", "GlobalError", "RootLayout", "Screen", "Template", "App", "Default", "Metadata"}

# id, nível, mensagem, regex aplicada ao arquivo inteiro (sem comentários)
LINE_RULES = [
    ("zoom", "ERRO", "zoom bloqueado", r"user-scalable\s*=\s*(?:no|0)\b|userScalable\s*:\s*false|maximum-?[sS]cale\s*[=:]\s*['\"]?1(?:\.0)?(?![\d.])"),
    ("paste", "ERRO", "colar bloqueado", r"onPaste=\{[^}]*preventDefault"),
    ("font-scale", "ERRO", "Dynamic Type desligado", r"allowFontScaling\s*=\s*\{?\s*false"),
    ("transition-all", "AVISO", "transition: all", r"transition:\s*all\b|\btransition-all\b"),
    ("animate-layout", "AVISO", "animando propriedade de layout", r"transition(?:-property)?:\s*(?:width|height|top|left|margin|padding)\b|\btransition-\[(?:width|height|top|left)"),
    ("ease-in", "AVISO", "ease-in em interface", r"\bease-in\b(?!-)"),
    ("scale-zero", "AVISO", "animação a partir de scale(0)", r"scale\(0\)|\bscale-0\b"),
    ("touchable", "AVISO", "TouchableOpacity: preferir Pressable com estado", r"<TouchableOpacity\b"),
    ("header-off", "AVISO", "header nativo desligado (ok se a navegação filha tem o seu)", r"headerShown:\s*false"),
    ("slop-gradient", "AVISO", "gradiente roxo/neon", r"\b(?:from|to|via)-(?:purple|violet|fuchsia|indigo)-\d"),
    ("gradient-text", "AVISO", "texto com gradiente", r"\bbg-clip-text\b|background-clip:\s*text"),
    ("glass", "AVISO", "blur: é barra/sheet/menu?", r"\bbackdrop-blur|backdrop-filter:\s*blur"),
    ("side-stripe", "AVISO", "faixa lateral colorida", r"\bborder-(?:l|r)-(?:[248])\b|border-(?:left|right):\s*[2-9]px"),
    ("emoji", "AVISO", "emoji na interface", r"[\U0001F300-\U0001FAFF\u2728\u26A1]"),
    ("viewport-units", "AVISO", "100vh/100vw: preferir dvh/svh e 100%", r"\b100v[hw]\b|\b[wh]-screen\b"),
    ("buzzword", "AVISO", "copy genérica", r"(?i)\b(?:revolucion\w+|inovador\w*|potencialize|sem complicação|eleve seu|transforme (?:seu|sua)|seamless|supercharge|unlock the)\b"),
    ("placeholder", "AVISO", "texto de enchimento", r"(?i)\blorem ipsum\b|\[confirmar:|\bAcme\b"),
    ("tiny-font", "AVISO", "fonte menor que 11", r"fontSize:\s*(?:\d|10)(?![\d.])|font-size:\s*(?:\d|10)px|\btext-\[(?:\d|10)px\]"),
]
COLOR = ("hard-color", "ERRO", "cor fixa: usar token",
         r"(?<!href=[\"'])(?<!url\()#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b(?![\w-])|\b(?:rgba?|hsla?|oklch)\(\s*[\d.]")
LINE_RULES = [(i, l, m, re.compile(r)) for i, l, m, r in LINE_RULES]
COLOR_RX = re.compile(COLOR[3])

# regras de design system: (id, nível, mensagem, extensões, regex)
CODE = (".tsx", ".jsx", ".ts", ".js")
DS_RULES = [
    ("arbitrary-value", "ERRO", "valor arbitrário: criar ou usar token", CODE + (".html",),
     r"(?<![\w-])[a-z][\w:-]*-\[(?!var\()[^\]\s]*?\d(?:px|rem|em|ms|s)(?![a-z])[^\]\s]*\]"),
    ("style-literal", "ERRO", "medida fixa no estilo: usar token", CODE,
     r"\b(?:padding\w*|margin\w*|gap|rowGap|columnGap|border\w*Radius|borderRadius|fontSize|lineHeight|letterSpacing|fontWeight|duration|zIndex|width|height|minWidth|minHeight|top|left|right|bottom)\s*:\s*[\"']?-?(?:[2-9]|\d{2,})(?:\.\d+)?(?:px|rem|ms)?[\"']?(?=\s*[,}\n])"),
    ("css-literal", "AVISO", "medida fixa no CSS fora dos tokens", (".css", ".scss"),
     r"\b(?:padding|margin|gap|border-radius|font-size)(?:-\w+)?:[^;{}]*?\b(?:[2-9]|\d{2,})px"),
    ("hard-url", "AVISO", "URL fixa: mover para a configuração", CODE,
     r"[\"'`]https?://(?!www\.w3\.org)[^\"'`\s]+"),
]
DS_RULES = [(i, l, m, e, re.compile(r)) for i, l, m, e, r in DS_RULES]
TEXT_ATTR = re.compile(r"(?<![\w-])(?:placeholder|title|label|aria-label|accessibilityLabel|accessibilityHint|alt)=[\"']([^\"'{}]*[^\W\d_]{2}[^\"'{}]*)[\"']")

def text_rules(text):
    """Texto de interface escrito dentro do componente."""
    for name, attrs, start, end in tags(text):
        for m in TEXT_ATTR.finditer(attrs):
            yield "hard-text", "ERRO", f"texto fixo em atributo: {m[1][:30]!r}", start
        if attrs.rstrip().endswith("/"):
            continue
        nxt = text.find("<", end)
        chunk = text[end:nxt] if nxt > 0 else ""
        plain = re.sub(r"\{[^{}]*\}|&\w+;", "", chunk).strip()
        if re.search(r"[^\W\d_]{2}", plain) and "{" not in plain and "}" not in plain \
                and text.startswith(("</", "<"), nxt) and (text.startswith(f"</{name}", nxt) or re.match(r"<[A-Za-z/]", text[nxt:nxt + 2])) \
                and not re.search(r"[=;]|=>|\breturn\b", plain):
            yield "hard-text", "ERRO", f"texto fixo no JSX: {plain[:30]!r}", end

def strip_comments(text):
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))
    text = re.sub(r"(?<![^\s{(;,])/\*.*?\*/|<!--.*?-->", blank, text, flags=re.S)
    return re.sub(r"(?m)^[ \t]*//.*$", blank, text)

def tags(text):
    """(nome, atributos, início, fim) de cada tag de abertura, mesmo em várias linhas."""
    for m in re.finditer(r"<([A-Za-z][\w.]*)", text):
        i, depth, quote = m.end(), 0, ""
        while i < len(text) and i - m.end() < 3000:
            c = text[i]
            if quote:
                quote = "" if c == quote else quote
            elif c in "\"'`":
                quote = c
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            elif c == ">" and depth <= 0:
                yield m[1], text[m.end():i], m.start(), i + 1
                break
            elif c == "<" and depth <= 0:
                break
            i += 1

def has(attrs, *names):
    return any(re.search(rf"(?<![\w-]){n}(?![\w-])", attrs) for n in names)

def tag_rules(text):
    for name, a, start, end in tags(text):
        spread = "{..." in a
        if name in ("img", "Image") and re.search(r"\bsrc=|\bsource=", a) and not spread \
                and not has(a, "alt", "accessibilityLabel", "accessible", "aria-hidden"):
            yield "img-alt", "ERRO" if "src=" in a else "AVISO", "imagem sem texto alternativo", start
        if name in ("div", "span", "li") and has(a, "onClick") and not (has(a, "role") and has(a, "onKeyDown", "onKeyUp")):
            yield "click-div", "ERRO", "clique em elemento sem role e teclado: usar button", start
        if name in ("input", "select", "textarea") and not spread and not re.search(r"type=[\"'](hidden|submit|button|reset)", a) \
                and not has(a, "aria-label", "aria-labelledby", "id"):
            before = text[:start]
            if before.rfind("<label") <= before.rfind("</label"):
                yield "field-label", "ERRO", "campo sem rótulo", start
        if name == "TextInput" and not spread and not has(a, "accessibilityLabel", "accessibilityLabelledBy", "aria-label"):
            yield "field-label-rn", "AVISO", "TextInput sem accessibilityLabel", start
        if name == "button" and not spread and not has(a, "aria-label", "aria-labelledby", "title") \
                and re.match(r"\s*(<[A-Z][\w.]*(\s[^<>]*)?/>|<svg\b(?:(?!</svg>|sr-only).)*</svg>)\s*</button>", text[end:], re.S):
            yield "icon-button", "ERRO", "botão só com ícone sem nome acessível", start
        if name == "Pressable" and not spread and "pressed" not in a and not has(a, "android_ripple"):
            yield "press-state", "AVISO", "Pressable sem estado pressed", start
        if re.search(r"\boutline-none\b", a) and "focus-visible:" not in a and "focus:" not in a:
            yield "outline", "AVISO", "outline removido sem foco visível na mesma tag", start

def file_rules(text, suffix):
    if suffix in (".css", ".scss") and re.search(r"outline:\s*(none|0)\b", text) and ":focus-visible" not in text:
        yield "outline", "AVISO", "outline removido sem :focus-visible no arquivo", re.search(r"outline:\s*(none|0)\b", text).start()
    m = re.search(r"\bwithSpring\(|\bwithRepeat\(|from [\"'](framer-motion|motion/react)[\"']|@keyframes", text)
    if m and not re.search(r"useReducedMotion|prefers-reduced-motion|motion-reduce|ReduceMotion", text):
        yield "reduced-motion", "AVISO", "animação sem tratar redução de movimento (ou está no CSS global?)", m.start()
    if "<ScrollView" in text and "FlatList" not in text:
        m = re.search(r"<ScrollView[^>]*>(?:(?!</ScrollView>).)*?\.map\(", text, re.S)
        if m:
            yield "long-list", "AVISO", "map dentro de ScrollView: a lista é curta?", m.start()

def files(paths):
    for p in map(pathlib.Path, paths):
        if not p.exists():
            raise SystemExit(f"não existe: {p}")
        if p.is_file():
            if p.suffix in EXT:
                yield p
            continue
        for f in sorted(p.rglob("*")):
            parts = f.relative_to(p).parts[:-1]
            if not f.is_file() or f.suffix not in EXT or SKIP.intersection(parts):
                continue
            if any(d in SKIP_AT_ROOT and (p.joinpath(*parts[:i]) / "package.json").exists() for i, d in enumerate(parts)):
                continue
            yield f

def lint(f):
    raw = f.read_text(errors="replace")
    text = strip_comments(raw)
    found = [(i, l, m, x.start()) for i, l, m, rx in LINE_RULES for x in rx.finditer(text)]
    dirs = set(f.parts[:-1])
    tokens_ok = bool(TOKEN_FILE.match(f.name) or dirs & TOKEN_DIR)
    data_ok = tokens_ok or bool(DATA_FILE.search(f.name) or dirs & DATA_DIR)
    if not tokens_ok:
        found += [(COLOR[0], COLOR[1], COLOR[2], x.start()) for x in COLOR_RX.finditer(text)]
    for i, l, m, exts, rx in DS_RULES:
        if f.suffix in exts and not (data_ok if i == "hard-url" else tokens_ok):
            found += [(i, l, m, x.start()) for x in rx.finditer(text)]
    if f.suffix in (".tsx", ".jsx") and not data_ok:
        found += list(text_rules(text))
    if f.suffix in (".tsx", ".jsx", ".html", ".js"):
        found += list(tag_rules(text))
    found += list(file_rules(text, f.suffix))
    lines = raw.split("\n")
    seen = set()
    for rule, level, msg, pos in sorted(found, key=lambda x: x[3]):
        n = text.count("\n", 0, pos) + 1
        if (rule, n) in seen:
            continue
        seen.add((rule, n))
        waiver = re.search(rf"ui-lint-ignore\s+{rule}\s*:\s*([^*}}\n]{{8,}})", "\n".join(lines[max(0, n - 2):n]))
        yield {"id": rule, "level": level, "msg": msg, "file": str(f), "line": n,
               "waived": waiver[1].strip() if waiver else None}

def project_root(path):
    p = pathlib.Path(path).resolve()
    for d in (p, *p.parents):
        if (d / "package.json").exists():
            return d
    return p if p.is_dir() else p.parent

def project_rules(paths, linted):
    """Coisas criadas duas vezes, olhando o projeto inteiro; só reporta o que toca os arquivos analisados."""
    names, classes, has_button = {}, {}, False
    for f in files([project_root(paths[0])]):
        if f.suffix not in (".tsx", ".jsx"):
            continue
        text = strip_comments(f.read_text(errors="replace"))
        base = re.sub(r"\.(ios|android|web|native)(?=\.[jt]sx$)", "", str(f))
        for m in re.finditer(r"export\s+(?:default\s+)?(?:async\s+)?(?:function|const|class)\s+([A-Z]\w*[a-z]\w*)", text):
            if m[1] not in NOT_UNIQUE:
                names.setdefault(m[1], {})[base] = (f, text.count("\n", 0, m.start()) + 1)
                has_button |= m[1] == "Button"
        for m in re.finditer(r"class(?:Name)?=[\"']([^\"']{40,})[\"']", text):
            classes.setdefault(" ".join(sorted(m[1].split())), []).append((f, text.count("\n", 0, m.start()) + 1))
    touched = {f.resolve(): str(f) for f in linted}
    def finding(rule, level, msg, f, line):
        return {"id": rule, "level": level, "msg": msg, "file": touched[f.resolve()], "line": line, "waived": None}
    for name, where in names.items():
        if len(where) > 1:
            for f, line in where.values():
                if f.resolve() in touched:
                    others = ", ".join(str(o) for o, _ in where.values() if o != f)
                    yield finding("dup-component", "ERRO", f"{name} também existe em {others}", f, line)
    for where in classes.values():
        if len(where) >= 3:
            for f, line in where:
                if f.resolve() in touched:
                    yield finding("dup-classes", "AVISO", f"mesma lista de classes em {len(where)} lugares: virar componente ou variante", f, line)
    if has_button:
        for f in linted:
            if f.suffix in (".tsx", ".jsx") and "ui" not in f.parts:
                text = strip_comments(f.read_text(errors="replace"))
                for m in re.finditer(r"<(?:button|Pressable)\b", text):
                    yield finding("raw-control", "AVISO", "já existe Button: usar o componente", f.resolve(), text.count("\n", 0, m.start()) + 1)

def key(x):
    line = pathlib.Path(x["file"]).read_text(errors="replace").split("\n")[x["line"] - 1].strip()
    return f"{pathlib.Path(x['file']).resolve()}|{x['id']}|{line}"

def run(paths, baseline=None):
    fs = list(files(paths))
    found = [x for f in fs for x in lint(f)]
    if fs:
        found += list(project_rules(paths, fs))
    if baseline:
        old = set(json.loads(pathlib.Path(baseline).read_text()))
        found = [x for x in found if key(x) not in old]
    return fs, found

def main(args):
    as_json = "--json" in args
    args = [a for a in args if a != "--json"]
    opts = {}
    for flag in ("--baseline", "--save-baseline"):
        if flag in args:
            i = args.index(flag)
            opts[flag], args = args[i + 1], args[:i] + args[i + 2:]
    paths = args
    if not paths:
        raise SystemExit(__doc__)
    fs, found = run(paths, opts.get("--baseline"))
    if "--save-baseline" in opts and fs:
        pathlib.Path(opts["--save-baseline"]).write_text(json.dumps(sorted(key(x) for x in found), ensure_ascii=False, indent=1))
        print(f"linha de base: {len(found)} itens existentes registrados")
        return 0
    live = [x for x in found if not x["waived"]]
    errors = sum(x["level"] == "ERRO" for x in live)
    if as_json:
        print(json.dumps({"files": len(fs), "findings": found}, ensure_ascii=False))
    else:
        for x in live:
            print(f"{x['level']} {x['file']}:{x['line']} [{x['id']}] {x['msg']}")
        for x in found:
            if x["waived"]:
                print(f"DISPENSADO {x['file']}:{x['line']} [{x['id']}] {x['waived']}")
        print(f"{len(fs)} arquivos, {errors} erros, {len(live) - errors} avisos, {len(found) - len(live)} dispensados")
    if not fs:
        print("NÃO VERIFICADO: nenhum arquivo de interface encontrado", file=sys.stderr)
        return 2
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

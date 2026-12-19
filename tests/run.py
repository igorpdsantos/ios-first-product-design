#!/usr/bin/env python3
"""Testa os verificadores. Uso: python3 tests/run.py  (o teste da sonda exige Google Chrome instalado)."""
import html
import json
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
FX = ROOT / "tests" / "fixtures"
CHROME = pathlib.Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
fail = []

def check(name, ok, extra=""):
    print(("ok    " if ok else "FALHA ") + name + ("" if ok else f"  {extra}"))
    ok or fail.append(name)

def py(*args):
    r = subprocess.run([sys.executable, "-B", *map(str, args)], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr

S = ROOT / "scripts"
code, out = py(S / "lint_ui.py", "--json", FX / "web")
ids = {x["id"] for x in json.loads(out)["findings"]}
want = {"zoom", "paste", "font-scale", "img-alt", "click-div", "icon-button", "field-label", "transition-all",
        "outline", "slop-gradient", "emoji", "buzzword", "touchable", "hard-color", "press-state", "reduced-motion",
        "arbitrary-value", "style-literal", "hard-text"}
check("lint acha os defeitos plantados", code == 1 and want <= ids, f"faltou {want - ids}")
code, out = py(S / "lint_ui.py", FX / "clean")
check("lint não acusa código correto", code == 0 and "0 erros, 0 avisos, 1 dispensados" in out, out)
with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d)
    (d / "components" / "ios").mkdir(parents=True)
    (d / "package.json").write_text("{}")
    (d / "components" / "ios" / "A.tsx").write_text("<img\n src='x'\n/>")
    (d / "ios").mkdir()
    (d / "ios" / "B.js").write_text("transition: all")
    code, out = py(S / "lint_ui.py", d)
    check("lint lê components/ios e pula ios/ na raiz", "A.tsx:1" in out and "B.js" not in out, out)
    state = d / "state.json"
    codes = []
    for i in range(3):
        (d / "components" / "ios" / "A.tsx").write_text("<img src='x' />" + " " * i)
        codes.append(py(S / "gate.py", state, d / "components")[0])
    check("gate abre na 3ª rodada", codes == [1, 1, 3], codes)
    empty = d / "vazio"
    empty.mkdir()
    check("nada para ler = não verificado", py(S / "lint_ui.py", empty)[0] == 2)
    app = d / "app"
    app.mkdir()
    (app / "page.tsx").write_text('<Link href="/precos">p</Link>\n<input name="email" />\n<button onClick={salvar} data-testid="s">s</button>\ntrack("signup_done")')
    py(S / "preserve.py", "snapshot", d / "inv.json", app)
    check("preserve sem mudança passa", py(S / "preserve.py", "compare", d / "inv.json", app)[0] == 0)
    (app / "page.tsx").write_text("<div/>")
    code, out = py(S / "preserve.py", "compare", d / "inv.json", app)
    check("preserve acusa o que sumiu", code == 1 and all(x in out for x in ("/precos", "email", "salvar", "signup_done")), out)
    proj = d / "proj"
    for sub_ in ("components/ui", "components/home", "theme"):
        (proj / sub_).mkdir(parents=True)
    (proj / "package.json").write_text("{}")
    (proj / "theme" / "tokens.ts").write_text("export const space = {\n  md: 16,\n};\n")
    (proj / "components/ui/Button.tsx").write_text("export function Button({ label, variant }) { return <button>{label}</button>; }")
    (proj / "components/home/Card.tsx").write_text("export function Card() { return <div/>; }")
    base = d / "base.json"
    py(S / "lint_ui.py", "--save-baseline", base, proj)
    (proj / "components/home/Button.tsx").write_text("export const Button = () => <button/>;")
    code, out = py(S / "lint_ui.py", "--baseline", base, proj)
    check("acusa componente criado duas vezes e botão cru", code == 1 and "dup-component" in out and "raw-control" in out, out)
    code, out = py(S / "ds_inventory.py", proj)
    check("inventário lista componentes e tokens", all(x in out for x in ("Button(label, variant)", "Card()", "md")), out)
    (proj / "components/home/Button.tsx").unlink()
    check("linha de base ignora o que já existia", py(S / "lint_ui.py", "--baseline", base, proj)[0] == 0)
    if CHROME.exists():
        page = (FX / "page.html").read_text()
        probe = (S / "probe.js").read_text()
        inject = ("<script>addEventListener('load',()=>{const o=document.createElement('pre');o.id='probe-out';"
                  f"o.textContent=(0,eval)({json.dumps(probe)});document.body.append(o)}})</script></body>")
        (d / "p.html").write_text(page.replace("</body>", inject))
        r = subprocess.run([str(CHROME), "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={d}/chrome",
                            "--window-size=500,900", "--virtual-time-budget=3000", "--dump-dom", (d / "p.html").as_uri()],
                           capture_output=True, text=True, timeout=90)
        m = re.search(r'<pre id="probe-out">(.*?)</pre>', r.stdout, re.S)
        if not m:
            check("sonda roda no Chrome", False, r.stderr[-400:])
        else:
            res = json.loads(html.unescape(m[1]))
            ids = set(res["counts"])
            want = {"overflow-x", "contrast", "tiny-text", "target-24", "no-name", "ios-zoom", "broken-img", "img-alt",
                    "heading-skip", "nested-card"}
            check("sonda acha os defeitos plantados", want <= ids, f"faltou {want - ids} em {ids}")
            contrast = [f["where"] for f in res["findings"] if f["id"] == "contrast"]
            check("sonda não reprova texto oklch com bom contraste", not any("bom contraste" in c for c in contrast), contrast)
            check("sonda declara o que não mediu", any("gradiente" in n for n in res["notMeasured"]), res["notMeasured"])
            print(f"      (largura medida: {res['width']}px)")
    else:
        print("PULADO sonda: Chrome não encontrado")
print(f"\n{len(fail)} falha(s)")
sys.exit(1 if fail else 0)

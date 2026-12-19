#!/usr/bin/env python3
"""Conta rodadas do gate para não girar sem fim. Uso: gate.py ESTADO.json [--baseline B.json] CAMINHO [CAMINHO ...]
Guarde ESTADO.json fora do repositório. Uma rodada só conta se os arquivos mudaram. Máximo 3.
Saída: 0 limpo, 1 corrigir, 2 não verificado, 3 ABERTO (entregar relatando o que falta)."""
import hashlib
import json
import pathlib
import sys

from lint_ui import run

MAX = 3

def main(args):
    if len(args) < 2:
        raise SystemExit(__doc__)
    baseline = None
    if "--baseline" in args:
        i = args.index("--baseline")
        baseline, args = args[i + 1], args[:i] + args[i + 2:]
    state = pathlib.Path(args[0])
    data = json.loads(state.read_text()) if state.exists() else {"round": 0, "hash": ""}
    files, found = run(args[1:], baseline)
    if not files:
        print("NÃO VERIFICADO: nenhum arquivo de interface encontrado")
        return 2
    digest = hashlib.sha256(b"".join(str(f).encode() + f.read_bytes() for f in files)).hexdigest()
    if digest != data["hash"]:
        data = {"round": data["round"] + 1, "hash": digest}
        state.parent.mkdir(parents=True, exist_ok=True)
        state.write_text(json.dumps(data))
    errors = [x for x in found if x["level"] == "ERRO" and not x["waived"]]
    for x in errors:
        print(f"ERRO {x['file']}:{x['line']} [{x['id']}] {x['msg']}")
    if not errors:
        print(f"rodada {data['round']}: lint sem erro (avisos: rodar lint_ui.py)")
        return 0
    if data["round"] >= MAX:
        print(f"rodada {data['round']}: ABERTO. Parar de iterar e relatar estes {len(errors)} erros.")
        return 3
    print(f"rodada {data['round']} de {MAX}: corrigir e rodar de novo")
    return 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

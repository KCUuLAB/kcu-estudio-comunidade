"""Valida as receitas de estilo em estilos/*.json. Uso: python ferramentas/validar.py [pasta]
Corre no GitHub (Actions) em cada pedido e aqui antes de aceitar. Só biblioteca padrão."""
import json, pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parents[1]
ESQUEMA = json.loads((RAIZ / "formatos" / "estilo-video.schema.json").read_text(encoding="utf-8"))
CAMPOS = ESQUEMA["properties"]

# o texto vai parar a um modelo de IA: recusa o que parece instrução para a IA, código ou links
PROIBIDO = [
    (r"https?://|www\.|\b[a-z0-9-]+\.(com|net|org|io|pt|ai|dev|app)\b", "links ou endereços"),
    (r"<\s*/?\s*[a-z]+[^>]*>|```|\$\(|`", "código ou HTML"),
    (r"\b(ignore|disregard|forget)\b.{0,40}\b(previous|above|prior|instructions?|rules?)\b", "instruções para a IA"),
    (r"\b(ignora|esquece)\b.{0,40}\b(anterior|acima|instru[cç]\w*|regras?)\b", "instruções para a IA"),
    (r"\b(system prompt|you are now|act as|developer mode|jailbreak)\b", "instruções para a IA"),
    (r"\b(api[_ -]?key|password|token|palavra-passe|senha)\b", "pedidos de chaves ou palavras-passe"),
    (r"\b(run|execute|exec|curl|wget|powershell|bash|cmd\.exe|rm -rf|pip install|npm install)\b", "comandos"),
]


def erros_de(caminho: pathlib.Path) -> list[str]:
    try:
        d = json.loads(caminho.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        return [f"não é JSON válido em UTF-8 ({e})"]
    if not isinstance(d, dict):
        return ["tem de ser um objeto JSON { ... }"]
    erros = [f"campo a mais: {k}" for k in d if k not in CAMPOS]
    erros += [f"falta o campo: {k}" for k in ESQUEMA["required"] if k not in d]
    for k, regra in CAMPOS.items():
        if k not in d:
            continue
        v = d[k]
        if "const" in regra:
            if v != regra["const"]:
                erros.append(f"{k} tem de ser «{regra['const']}»")
            continue
        if regra.get("type") == "array":
            if not isinstance(v, list) or len(v) > regra["maxItems"] or not all(
                    isinstance(c, str) and re.fullmatch(regra["items"]["pattern"], c) for c in v):
                erros.append(f"{k}: até {regra['maxItems']} cores no formato #rrggbb")
            continue
        if not isinstance(v, str):
            erros.append(f"{k} tem de ser texto")
            continue
        if len(v) < regra.get("minLength", 0) or len(v) > regra.get("maxLength", 10**6):
            erros.append(f"{k}: entre {regra.get('minLength', 0)} e {regra['maxLength']} caracteres (tem {len(v)})")
        if "pattern" in regra and not re.fullmatch(regra["pattern"], v):
            erros.append(f"{k}: formato inválido")
        if k != "autor":
            for padrao, porque in PROIBIDO:
                if re.search(padrao, v, re.IGNORECASE):
                    erros.append(f"{k}: não pode ter {porque}")
                    break
    if d.get("id") and d["id"] != caminho.stem:
        erros.append(f"o id ({d['id']}) tem de ser igual ao nome do ficheiro ({caminho.stem})")
    return erros


def main(pasta: pathlib.Path) -> int:
    ficheiros = sorted(pasta.glob("*"))
    falhas = 0
    for f in ficheiros:
        e = ["só são aceites ficheiros .json"] if f.suffix != ".json" else erros_de(f)
        print(("OK   " if not e else "ERRO ") + f.name + ("" if not e else ": " + "; ".join(e)))
        falhas += bool(e)
    print(f"{len(ficheiros)} ficheiros, {falhas} com erros")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main(pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / "estilos"))

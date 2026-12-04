"""Valida a skill, as referências, a licença, os casos de aceitação e o ZIP.

Uso: python tools/validar.py
Requer PyYAML (pip install pyyaml). Termina com código 1 se alguma verificação falhar.
"""
from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
SKILL = "ciberlei-pt-ue"
PASTA = RAIZ / SKILL
ZIP = RAIZ / "dist" / f"{SKILL}.zip"

falhas: list[str] = []


def ok(cond: bool, msg: str) -> None:
    print(("OK    " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


def frontmatter(texto: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    if not m:
        return {}
    return yaml.safe_load(m.group(1)) or {}


def verificar_skill() -> None:
    bruto = (PASTA / "SKILL.md").read_bytes()
    ok(b"\r\n" not in bruto, "SKILL.md com fins de linha LF")
    texto = bruto.decode("utf-8").replace("\r\n", "\n")
    ok(not texto.startswith("\ufeff"), "SKILL.md sem BOM")
    fm = frontmatter(texto)
    ok(bool(fm), "SKILL.md tem frontmatter YAML válido")
    nome = fm.get("name", "")
    desc = fm.get("description", "")
    ok(nome == PASTA.name, f"name igual ao nome da pasta ({nome!r})")
    ok(bool(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nome)), "name em minúsculas com hífenes")
    ok(len(nome) <= 64, f"name com {len(nome)} caracteres (máx. 64)")
    ok(0 < len(desc) <= 200, f"description com {len(desc)} caracteres (máx. 200 no claude.ai)")
    ok(set(fm) <= {"name", "description"}, f"campos do frontmatter: {sorted(fm)}")
    linhas = texto.count("\n")
    ok(linhas < 500, f"SKILL.md com {linhas} linhas (recomendado < 500)")


def verificar_ligacoes() -> None:
    for md in sorted(PASTA.rglob("*.md")):
        texto = md.read_text(encoding="utf-8")
        for alvo in re.findall(r"\]\(([^)]+)\)", texto):
            if re.match(r"https?://|mailto:|#", alvo):
                continue
            destino = (md.parent / alvo.split("#")[0]).resolve()
            ok(destino.exists(), f"{md.relative_to(RAIZ).as_posix()}: ligação interna {alvo}")
        for url in re.findall(r"https?://[^\s)>|]+", texto):
            ok(url.startswith("https://") or url.startswith("http://data.europa.eu/eli/"),
               f"{md.name}: URL segura ou ELI oficial {url[:70]}")


def verificar_higiene() -> None:
    invisiveis = re.compile("[" + "".join(map(chr, (0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF, 0xAD))) + chr(0x202A) + "-" + chr(0x202E) + "]")
    caminhos = re.compile(r"[A-Za-z]:[\\/]+Users[\\/]+\w|/home/\w|/Users/\w")
    email = re.compile(r"[\w.+-]+@([\w-]+(?:\.[\w-]+)+)")
    dominios_ok = ("example", "test", "cncs.gov.pt", "cert.pt")
    for f in sorted(RAIZ.rglob("*")):
        if not f.is_file() or any(p in f.parts for p in ("dist", ".git", "__pycache__", ".venv", "venv")):
            continue
        # Saída local de tools/testar_skill.py: ignorada pelo git e nunca publicada.
        if f.relative_to(RAIZ).as_posix().startswith("testes/resultados/"):
            continue
        if f.suffix not in {".md", ".py", ".txt", ""} and f.name not in {"LICENSE", ".gitignore"}:
            continue
        texto = f.read_text(encoding="utf-8")
        rel = f.relative_to(RAIZ).as_posix()
        ok(not invisiveis.search(texto), f"{rel}: sem caracteres invisíveis")
        if f.name == "validar.py":
            continue
        ok(not caminhos.search(texto), f"{rel}: sem caminhos pessoais")
        estranhos = [d for d in email.findall(texto) if not d.endswith(dominios_ok)]
        ok(not estranhos, f"{rel}: sem emails fora de domínios oficiais ou de exemplo {estranhos}")


def verificar_fontes() -> None:
    texto = (PASTA / "references" / "fontes.md").read_text(encoding="utf-8")
    ok(re.search(r"verificação.*\d{4}-\d{2}-\d{2}", texto) is not None, "fontes.md tem data de verificação")
    for termo in ["diariodarepublica.pt", "eur-lex.europa.eu", "cncs.gov.pt", "32022L2555",
                  "32024R2847", "32016R0679", "32022R2554", "32013L0040", "756-2026", "125-2025"]:
        ok(termo in texto, f"fontes.md cita {termo}")
    lab = (PASTA / "references" / "laboratorio.md").read_text(encoding="utf-8")
    ok(re.search(r"Verificado em \d{4}-\d{2}-\d{2}", lab) is not None, "laboratorio.md tem data de verificação")


def verificar_licenca() -> None:
    texto = (RAIZ / "LICENSE").read_text(encoding="utf-8")
    frases = [
        "MIT License",
        "Permission is hereby granted, free of charge, to any person obtaining a copy",
        "The above copyright notice and this permission notice shall be included in all",
        'THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR',
        "OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE",
    ]
    for frase in frases:
        ok(frase in texto, f"LICENSE contém: {frase[:50]}")
    titular = re.search(r"Copyright \(c\) (\d{4}) (.+)", texto)
    ok(titular is not None, f"LICENSE com titular: {titular.group(2) if titular else '?'}")


def verificar_casos() -> None:
    texto = (RAIZ / "testes" / "casos-de-aceitacao.md").read_text(encoding="utf-8")
    for n in range(1, 9):
        ok(f"### B{n}." in texto, f"caso B{n} presente")
    for n in range(1, 6):
        ok(f"| A{n} |" in texto, f"caso de disparo A{n} presente")
    ok("## Parte C" in texto, "caso de recusa de conteúdo ofensivo presente")
    for termo in ["Fonte inacessível", "Dia sem novidade", "Retificação", "efeitos diferidos",
                  "Proposta", "Bug bounty com âmbitos diferentes", "Dados inesperados",
                  "Publicidade não é autorização"]:
        ok(termo in texto, f"cenário «{termo}»")


def verificar_zip() -> None:
    ok(ZIP.exists(), f"ZIP existe em {ZIP.relative_to(RAIZ).as_posix()}")
    if not ZIP.exists():
        return
    with zipfile.ZipFile(ZIP) as z:
        ok(z.testzip() is None, "ZIP íntegro (CRC)")
        nomes = z.namelist()
        ok(all(n.startswith(f"{SKILL}/") for n in nomes), "todas as entradas dentro de ciberlei-pt-ue/")
        esperados = {f"{SKILL}/SKILL.md", f"{SKILL}/LICENSE",
                     f"{SKILL}/references/fontes.md", f"{SKILL}/references/laboratorio.md"}
        ok(esperados <= set(nomes), "ZIP contém SKILL.md, LICENSE e referências")
        ok(not any(re.search(r"README|testes/|exemplos/|tools/|\.git", n) for n in nomes),
           "ZIP sem README, testes, exemplos, ferramentas nem .git")
        for n in nomes:
            origem = RAIZ / "LICENSE" if n.endswith("/LICENSE") else PASTA / n.split("/", 1)[1]
            ok(z.read(n) == origem.read_bytes(), f"conteúdo igual ao original: {n}")


def main() -> None:
    for passo in (verificar_skill, verificar_ligacoes, verificar_higiene, verificar_fontes,
                  verificar_licenca, verificar_casos, verificar_zip):
        print(f"\n== {passo.__name__} ==")
        passo()
    print(f"\n{len(falhas)} falha(s).")
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()

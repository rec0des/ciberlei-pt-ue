"""Gera dist/ciberlei-pt-ue.zip com a pasta da skill na raiz e a licença lá dentro.

Uso: python tools/empacotar.py
"""
from __future__ import annotations

import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILL = "ciberlei-pt-ue"
DESTINO = RAIZ / "dist" / f"{SKILL}.zip"
DATA_FIXA = (2026, 1, 1, 0, 0, 0)  # datas fixas para o ZIP ser reprodutível


def entradas() -> list[tuple[Path, str]]:
    pasta = RAIZ / SKILL
    itens = [
        (f, f"{SKILL}/{f.relative_to(pasta).as_posix()}")
        for f in sorted(pasta.rglob("*"))
        if f.is_file() and "__pycache__" not in f.parts
    ]
    itens.append((RAIZ / "LICENSE", f"{SKILL}/LICENSE"))
    return itens


def main() -> None:
    DESTINO.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(DESTINO, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for origem, nome in entradas():
            info = zipfile.ZipInfo(nome, date_time=DATA_FIXA)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, origem.read_bytes())
    print(f"ZIP criado: {DESTINO.relative_to(RAIZ)}")
    for _, nome in entradas():
        print(f"  {nome}")


if __name__ == "__main__":
    main()

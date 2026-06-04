import sys
from pathlib import Path
from typing import Union

try:
    import docx
except Exception:
    docx = None


def read_text_file(path: Union[str, Path]) -> str:
    path_text = str(path)
    if path_text == "-":
        return sys.stdin.read()

    path_obj = Path(path_text)
    if not path_obj.exists():
        raise FileNotFoundError(f"File non trovato: {path_obj}")
    if not path_obj.is_file():
        raise ValueError(f"Percorso non valido: {path_obj}")

    extension = path_obj.suffix.lower()
    if extension == ".docx":
        if docx is None:
            raise RuntimeError("Supporto .docx non disponibile: installa 'python-docx' nel virtualenv.")
        # read docx paragraphs
        doc = docx.Document(path_obj)
        paragraphs = [p.text for p in doc.paragraphs]
        return "\n\n".join(paragraphs)

    if extension not in {".txt", ".md"}:
        raise ValueError(f"Formato non supportato: {extension}. Usa .txt, .md o .docx")

    return path_obj.read_text(encoding="utf-8")

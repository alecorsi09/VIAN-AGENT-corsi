from typing import List
from models.report import StyleReport


def analyze_text_style(text: str) -> StyleReport:
    # Semplice analisi di esempio: conteggio avverbi e frasi passive (usiamo regole di base)
    import re
    adv_count = len(re.findall(r"\b\w+mente\b", text, re.IGNORECASE))
    long_sentences = len([s for s in re.split(r"[.!?]+", text) if len(s.split()) > 20])
    suggestions = []
    if adv_count > 3:
        suggestions.append(f"Uso frequente di avverbi: {adv_count}. Valuta alternative più dinamiche.")
    if long_sentences:
        suggestions.append(f"Frasi lunghe: {long_sentences}. Valuta di spezzare per aumentare il ritmo.")
    score = max(0, 10 - adv_count)
    return StyleReport(score=score, suggestions=suggestions)

from models.report import NarrativeReport
import re


def analyze_text_narrative(text: str) -> NarrativeReport:
    # Analisi narrativa di base: percentuale dialogo e conteggio cambi scena (vuoti di riga)
    dialogues = re.findall(r"\".*?\"|\'.*?\'", text)
    dialogue_chars = sum(len(d) for d in dialogues)
    total_chars = len(text) if text else 1
    dialogue_percentage = round((dialogue_chars / total_chars) * 100, 2)
    scene_changes = len(re.findall(r"\n\s*\n", text))
    suggestions = []
    if dialogue_percentage < 10:
        suggestions.append("Bassa percentuale di dialogo: valuta di aumentarlo se il ritmo ne beneficia.")
    return NarrativeReport(dialogue_percentage=dialogue_percentage, scene_changes=scene_changes, suggestions=suggestions)

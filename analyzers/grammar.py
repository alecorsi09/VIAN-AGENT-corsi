import re
from typing import List

from models.report import GrammarIssue, GrammarReport

try:
    import spacy
    _nlp = spacy.load("it_core_news_sm")
except Exception as exc:  # pragma: no cover
    _nlp = None
    _SPACY_ERROR = exc


def analyze_text_grammar(text: str) -> GrammarReport:
    issues: List[GrammarIssue] = []

    issues.extend(check_punctuation_issues(text))
    issues.extend(check_repeated_words(text))
    issues.extend(check_long_sentences(text))
    issues.extend(check_high_frequency_words(text))

    if _nlp is not None:
        issues.extend(check_unknown_words(text))
        issues.extend(check_passive_voice(text))
    else:
        issues.append(
            GrammarIssue(
                description=(
                    "Controllo avanzato non disponibile: installa il modello spaCy "
                    "it_core_news_sm per verifiche di vocabolario e voce passiva."
                ),
                severity="info",
            )
        )

    summary = "Nessuna anomalia grammaticale rilevata." if not issues else f"{len(issues)} issue rilevate."
    return GrammarReport(issues=issues, summary=summary)


def check_punctuation_issues(text: str) -> List[GrammarIssue]:
    issues: List[GrammarIssue] = []
    if re.search(r"\s{2,}", text):
        issues.append(GrammarIssue(description="Trovati spazi doppi, verifica la punteggiatura e la formattazione."))
    duplicates = re.findall(r"([,;:.!?])\1+", text)
    if duplicates:
        issues.append(GrammarIssue(description="Punteggiatura duplicata rilevata (es. '..' o ',,')."))
    if re.search(r"\s+[,;:.!?]", text):
        issues.append(GrammarIssue(description="Spazio prima di un segno di punteggiatura rilevato."))
    return issues


def check_repeated_words(text: str) -> List[GrammarIssue]:
    issues: List[GrammarIssue] = []
    if _nlp is not None:
        tokens = [token.text.lower() for token in _nlp(text) if token.is_alpha]
    else:
        tokens = re.findall(r"\b[\w']+\b", text.lower(), re.UNICODE)
    repeated = set()
    for first, second in zip(tokens, tokens[1:]):
        if first == second and first not in repeated:
            repeated.add(first)
            issues.append(GrammarIssue(description=f"Ripetizione consecutiva della parola '{first}'."))
    return issues


def check_long_sentences(text: str) -> List[GrammarIssue]:
    issues: List[GrammarIssue] = []
    if _nlp is not None:
        sentences = [sent.text.strip() for sent in _nlp(text).sents if sent.text.strip()]
    else:
        sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    long_sentences = [sentence for sentence in sentences if len(re.findall(r"\b[\w']+\b", sentence, re.UNICODE)) > 40]
    if long_sentences:
        issues.append(GrammarIssue(description=f"{len(long_sentences)} frasi molto lunghe rilevate (>40 parole)."))
    return issues


def check_high_frequency_words(text: str) -> List[GrammarIssue]:
    issues: List[GrammarIssue] = []
    words = [w.lower() for w in re.findall(r"\b[\w']+\b", text, re.UNICODE)]
    if not words:
        return issues
    frequency = {}
    for token in words:
        frequency[token] = frequency.get(token, 0) + 1
    total = len(words)
    common = [word for word, count in frequency.items() if count >= 3 and count / total > 0.12 and word.isalpha()]
    if common:
        issues.append(GrammarIssue(description=f"Parole molto frequenti: {', '.join(sorted(common))}. Valuta sinonimi per maggiore varietà."))
    return issues


def check_unknown_words(text: str) -> List[GrammarIssue]:
    issues: List[GrammarIssue] = []
    if _nlp is None:
        return issues

    doc = _nlp(text)
    unknown = sorted({token.text.lower() for token in doc if token.is_alpha and token.is_oov and not token.is_stop and len(token.text) > 3})
    if unknown:
        sample = ", ".join(unknown[:8])
        issues.append(GrammarIssue(description=f"Parole fuori vocabolario rilevate: {sample}."))
    return issues


def check_passive_voice(text: str) -> List[GrammarIssue]:
    issues: List[GrammarIssue] = []
    if _nlp is None:
        return issues

    doc = _nlp(text)
    passive_sentences = set()
    for sent in doc.sents:
        if any(tok.dep_ in {"aux", "auxpass"} and tok.head.pos_ == "VERB" for tok in sent):
            passive_sentences.add(sent.text.strip())
    if passive_sentences:
        issues.append(GrammarIssue(description=f"Voce passiva rilevata in {len(passive_sentences)} frasi. Preferisci voce attiva per ritmo narrativo."))
    return issues

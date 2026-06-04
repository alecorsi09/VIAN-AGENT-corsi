import re
from typing import List

from models.report import TextStats

try:
    import spacy
    _nlp = spacy.load("it_core_news_sm")
except Exception:
    _nlp = None

try:
    import textstat
except ImportError:  # pragma: no cover
    textstat = None

WORD_PATTERN = re.compile(r"\b[\w']+\b", re.UNICODE)


def normalize_words(text: str) -> List[str]:
    if _nlp is not None:
        return [token.text.lower() for token in _nlp(text) if token.is_alpha]
    return [token.lower() for token in WORD_PATTERN.findall(text) if token.strip()]


def split_sentences(text: str) -> List[str]:
    if _nlp is not None:
        doc = _nlp(text)
        return [sent.text.strip() for sent in doc.sents if sent.text.strip()]
    sentences = re.split(r"[.!?]+", text)
    return [sentence.strip() for sentence in sentences if sentence.strip()]


def split_paragraphs(text: str) -> List[str]:
    paragraphs = re.split(r"\n\s*\n", text.strip())
    return [paragraph for paragraph in paragraphs if paragraph.strip()]


def count_syllables(text: str) -> int:
    return max(1, len(re.findall(r"[aeiouàèéìíîòóùúAEIOUÀÈÉÌÍÎÒÓÙÚ]", text)))


def compute_readability(text: str, word_count: int, sentence_count: int) -> float:
    if textstat is not None:
        try:
            return float(textstat.flesch_kincaid_grade(text))
        except Exception:
            pass
    if sentence_count == 0 or word_count == 0:
        return 0.0
    avg_words = word_count / sentence_count
    return 0.39 * avg_words + 11.8 * (count_syllables(text) / word_count) - 15.59


def analyze_text_stats(text: str) -> TextStats:
    words = normalize_words(text)
    word_count = len(words)
    character_count = len(text)
    sentences = split_sentences(text)
    sentence_count = len(sentences)
    paragraph_count = len(split_paragraphs(text))
    average_words_per_sentence = word_count / sentence_count if sentence_count else 0.0
    reading_time_minutes = word_count / 200.0 if word_count else 0.0
    unique_word_count = len(set(words))
    lexical_diversity = unique_word_count / word_count if word_count else 0.0
    readability_score = compute_readability(text, word_count, sentence_count)

    return TextStats(
        word_count=word_count,
        character_count=character_count,
        sentence_count=sentence_count,
        paragraph_count=paragraph_count,
        average_words_per_sentence=average_words_per_sentence,
        reading_time_minutes=reading_time_minutes,
        unique_word_count=unique_word_count,
        lexical_diversity=lexical_diversity,
        readability_score=readability_score,
    )

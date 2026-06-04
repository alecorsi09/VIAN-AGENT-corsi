from pydantic import BaseModel
from typing import List, Optional


class TextStats(BaseModel):
    word_count: int
    character_count: int
    sentence_count: int
    paragraph_count: int
    average_words_per_sentence: float
    reading_time_minutes: float
    unique_word_count: int
    lexical_diversity: float
    readability_score: float


class GrammarIssue(BaseModel):
    description: str
    severity: str = "warning"


class GrammarReport(BaseModel):
    issues: List[GrammarIssue] = []
    summary: str = "Nessuna anomalia strutturale rilevata."


class StyleReport(BaseModel):
    score: float
    suggestions: List[str] = []


class NarrativeReport(BaseModel):
    dialogue_percentage: float
    scene_changes: int
    suggestions: List[str] = []


class AnalysisReport(BaseModel):
    source: str
    stats: TextStats
    grammar: Optional[GrammarReport] = None
    style: Optional[StyleReport] = None
    narrative: Optional[NarrativeReport] = None

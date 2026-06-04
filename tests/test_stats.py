from analyzers.stats import analyze_text_stats


def test_analyze_text_stats_counts():
    text = "Ciao mondo. Questo è un test.\n\nUna seconda parte."
    stats = analyze_text_stats(text)

    assert stats.word_count == 9
    assert stats.sentence_count == 3
    assert stats.paragraph_count == 2
    assert stats.unique_word_count >= 8
    assert stats.reading_time_minutes > 0

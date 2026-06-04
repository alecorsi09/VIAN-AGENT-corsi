from analyzers.grammar import analyze_text_grammar


def test_analyze_text_grammar_repeated_word():
    text = "Ciao ciao mondo."
    report = analyze_text_grammar(text)

    assert any("Ripetizione consecutiva" in issue.description for issue in report.issues)

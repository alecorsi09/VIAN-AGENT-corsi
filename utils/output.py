from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from models.report import AnalysisReport


def print_analysis_report(report: AnalysisReport, verbose: bool = False) -> None:
    console = Console()
    console.rule("[bold blue]Analisi Testo[/bold blue]", style="blue")

    stats = report.stats
    table = Table(title="Statistiche generali", show_header=False, box=None)
    table.add_row("File:", report.source)
    table.add_row("Parole:", str(stats.word_count))
    table.add_row("Caratteri:", str(stats.character_count))
    table.add_row("Frasi:", str(stats.sentence_count))
    table.add_row("Paragrafi:", str(stats.paragraph_count))
    table.add_row("Media parole/frase:", f"{stats.average_words_per_sentence:.1f}")
    table.add_row("Tempo lettura:", f"{stats.reading_time_minutes:.1f} min")
    table.add_row("Vocabolario unico:", str(stats.unique_word_count))
    table.add_row("Diversità lessicale:", f"{stats.lexical_diversity:.2f}")
    table.add_row("Readability score:", f"{stats.readability_score:.1f}")
    console.print(table)

    if report.grammar is not None:
        if report.grammar.issues:
            console.rule("[bold yellow]Suggerimenti grammaticali[/bold yellow]", style="yellow")
            for issue in report.grammar.issues:
                icon = "⚠️" if issue.severity == "warning" else "❌"
                console.print(f"[bold yellow]{icon} {issue.description}[/bold yellow]")
            console.print(Panel(report.grammar.summary, title="Sintesi", style="yellow"))
        else:
            console.print(Panel("[green]Nessun problema grammaticale rilevato[/green]", title="Grammar Check", style="green"))

    if report.style is not None:
        console.rule("[bold magenta]Analisi Stilistica[/bold magenta]", style="magenta")
        console.print(f"Score stilistico: {report.style.score}")
        for s in report.style.suggestions:
            console.print(f"- {s}")

    if report.narrative is not None:
        console.rule("[bold cyan]Analisi Narrativa[/bold cyan]", style="cyan")
        console.print(f"Dialogo: {report.narrative.dialogue_percentage}% del testo")
        console.print(f"Cambi scena (paragrafi): {report.narrative.scene_changes}")
        for s in report.narrative.suggestions:
            console.print(f"- {s}")

    if verbose:
        console.rule("[bold magenta]Modalità dettagliata[/bold magenta]", style="magenta")
        console.print("[dim]Visualizzazione dettagliata completata.[/dim]")

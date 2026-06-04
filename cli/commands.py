import sys
from pathlib import Path

import typer
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

from analyzers.grammar import analyze_text_grammar
from analyzers.stats import analyze_text_stats
from models.report import AnalysisReport
from utils.file_handler import read_text_file
from utils.output import print_analysis_report

app = typer.Typer(help="Analizzatore di testi per scrittori di romanzi")
console = Console()


@app.command()
def analyze(
    file: str | None = typer.Argument(
        None,
        help="Percorso del file di testo (.txt/.md) o '-' per stdin.",
    ),
    text: str | None = typer.Option(
        None,
        "--text",
        "-t",
        help="Testo da analizzare direttamente.",
    ),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Mostra dettagli di analisi"),
    json_output: bool = typer.Option(False, "--json", help="Stampa output JSON"),
):
    """Analizza un testo e mostra statistiche e suggerimenti base."""
    if file and text:
        console.print("[bold red]Errore:[/bold red] specifica solo un input: file o testo.")
        raise typer.Exit(code=1)

    if not file and not text:
        console.print(Panel(
            "Scegli il tipo di input da usare per l'analisi:",
            title="Seleziona Input",
            subtitle="file o testo diretto",
            style="cyan",
        ))
        choice = Prompt.ask("Input", choices=["file", "text"], default="file")
        if choice == "file":
            # loop until a valid file path is provided or user types 'cancel'
            while True:
                candidate = Prompt.ask("Inserisci il percorso del file (.txt/.md) o 'cancel' per annullare")
                if not candidate or not candidate.strip():
                    console.print("[yellow]Percorso vuoto, riprova.[/yellow]")
                    continue
                candidate = candidate.strip()
                if candidate.lower() == "cancel":
                    console.print("[red]Operazione annullata dall'utente.[/red]")
                    raise typer.Exit(code=1)
                # allow '-' to read from stdin
                if candidate == "-":
                    file = "-"
                    break
                # expand user and resolve relatively
                p = Path(candidate).expanduser()
                try:
                    p = p.resolve()
                except Exception:
                    # resolution failed, continue with candidate as-is
                    pass
                if not p.exists():
                    console.print(f"[red]File non trovato:[/red] {p}")
                    continue
                if not p.is_file():
                    console.print(f"[red]Il percorso non è un file valido:[/red] {p}")
                    continue
                if p.suffix.lower() not in {".txt", ".md"}:
                    console.print(f"[red]Formato non supportato ({p.suffix}). Usa .txt o .md[/red]")
                    continue
                file = str(p)
                break
        else:
            text = Prompt.ask("Inserisci il testo da analizzare")

    try:
        if text is not None:
            text_to_analyze = text
            source = "testo diretto"
        else:
            text_to_analyze = read_text_file(file)
            source = file
    except Exception as exc:
        console.print(f"[bold red]Errore:[/bold red] {exc}")
        raise typer.Exit(code=1)

    stats = analyze_text_stats(text_to_analyze)
    grammar = analyze_text_grammar(text_to_analyze)
    report = AnalysisReport(stats=stats, grammar=grammar, source=source)

    if json_output:
        console.print(report.model_dump_json(indent=2), soft_wrap=True)
    else:
        print_analysis_report(report, verbose=verbose)

    sys.exit(0)

# AGENTS.md — Istruzioni rapide per agenti AI

Scopo: fornire indicazioni concise e azionabili per agenti AI che lavorano su questo repository.

Breve descrizione del progetto
- Analizzatore di testi per supporto alla scrittura di romanzi.
- CLI Python: entry point `analizzatore.py` (chiama `main.py` -> `cli/commands.py`).
- Architettura: moduli principali in `analyzers/`, `utils/`, `models/`, `cli/`.

Ambiente di sviluppo
- Python: usa l'ambiente virtuale `./.venv` (Python 3.13 nella macchina di sviluppo).
- Per eseguire comandi Python dal terminale usare il prefisso:

```powershell
& ".\.venv\Scripts\python.exe" <comando>
```

Comandi utili (da eseguire nella cartella di progetto)

```powershell
# Attiva venv (PowerShell)
.\.venv\Scripts\Activate.ps1

# Install dependencies
python -m pip install -r requirements.txt

# Esegui CLI
python analizzatore.py path\al\file.txt
python analizzatore.py --text "Testo di esempio"

# Leggi da stdin (pipe)
Get-Content .\mio_testo.txt -Raw | python analizzatore.py -

# Esegui test
python -m pytest -q

# Verifica sintassi di file specifici
python -m py_compile main.py cli\commands.py analyzers\stats.py analyzers\grammar.py utils\file_handler.py utils\output.py models\report.py analizzatore.py
```

File chiave
- `analizzatore.py`: wrapper e entry script per esecuzione diretta.
- `main.py`: avvia l'app Typer.
- `cli/commands.py`: definisce il comando `analyze` (supporta file, testo diretto, pannello interattivo).
- `analyzers/stats.py`: calcoli di statistiche e leggibilità.
- `analyzers/grammar.py`: regole base di controllo grammaticale (usa spaCy se disponibile).
- `utils/file_handler.py`: lettura file `.txt`/`.md` e supporto stdin (`-`).
- `utils/output.py`: formattazione report con `rich`.
- `models/report.py`: modelli `pydantic` per i risultati.

Linee guida rapide per l'agente
- Esegui prima i test: `python -m pytest -q`.
- Compila file Python modificati con `py_compile` prima di eseguire.
- Non modificare file esterni al repo o imposte di ambiente senza chiedere.
- Quando aggiungi dipendenze, aggiorna `requirements.txt`.
- Mantieni i cambiamenti minimi e mirati: preferisci patch piccole e testate.

Cosa cercare quando esplori il repo
- Punto di ingresso CLI e opzioni (`cli/commands.py`).
- Dipendenze installate (`requirements.txt`) e eventuale modello spaCy (`it_core_news_sm`).
- Test esistenti in `tests/` per capire aspettative.

Prossimi miglioramenti consigliati (non applicati automaticamente)
- Aggiungere `README.md` con comandi rapidi e obiettivi del progetto.
- Aggiungere controllo encoding/size file e supporto `.docx` nel `utils/file_handler.py`.
- Aggiungere flusso CI che esegue `pytest` e `py_compile` su commit.

---

File aggiunti/aggiornati:

- [AGENTS.md](AGENTS.md) — documento creato: istruzioni rapide per agenti AI.

Se vuoi, posso aggiornare `.github/copilot-instructions.md` invece o aggiungere esempi più specifici per task frequenti (fix tests, aggiungi feature, refactor).
# Local presentation kit

Use Python 3.11+ and install dependencies in an isolated environment. LibreOffice is optional for PDF export; Poppler supports page-count checks. No API keys or network access are needed after installation.

```sh
python -m venv .venv
# Activate the environment for your operating system
python -m pip install -r requirements.txt
python runtime/deck.py validate deck-record fixtures/business-record.json
python runtime/deck.py validate render-spec fixtures/fictional.json
python runtime/deck.py render fixtures/fictional.json output/example
# Optional PDF (requires LibreOffice):
python runtime/deck.py render fixtures/fictional.json output/with-pdf --pdf
python -m unittest discover -s tests -v
```

The render specification is a compact storyboard, not a substitute for evidence, business analysis and financial reconciliation. Layouts: cover, statement, columns, metrics, bar, line, table and process. Native charts use one comparable series and a light background. Use short source labels; keep confidential locators in a separate ledger. Every run writes to a new directory with a hash manifest. Outputs are explicitly marked drafts and require visual, financial and target-format review. Use other native presentation tools for bespoke layouts where necessary.

The fixture is fictional and tests file mechanics, not actual fundraising performance. The toolkit does not score an existing deck or modify arbitrary PowerPoint files.
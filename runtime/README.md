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

## Check a proposed financing

Run `python runtime/deck.py render fixtures/fictional.json output/funding --pdf --funding fixtures/funding.json`. The fictional funding exercise is separate from the layout demonstration. The renderer exports editable chart inputs and a dated funding check alongside the deck. The check does not change slide text, verify the underlying sources or reconcile a slide automatically. Compare the results to each funding claim and update the storyboard before final export.

Use integer minor units of one documented currency. Supply only unrestricted opening funds. Record each clearing event separately in increasing date and within-day order. Use one gross primary raise per scenario, receipts, fees and itemized uses tied to milestones. Model another size or closing date by changing a copy. A positive minimum_support is an unresolved reserve breach, even with positive ending cash. In the example USD 35 is needed before the close. Moving the close ahead of the invoice removes that gap. If timing or amounts are unknown, withhold any claim of funding adequacy and request the missing records. Check foreign exchange and additional tranches in a separate model.

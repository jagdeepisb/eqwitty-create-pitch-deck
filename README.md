<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
    <img src="assets/banner-light.svg" alt="Create a Pitch Deck" width="900">
  </picture>
</p>

# Create a Pitch Deck

A standalone methodology and optional local toolkit for building investor presentations from ideas, business documents and financial information. Start with whatever evidence you have. Develop a credible narrative, reconcile the numbers and create an editable presentation.

[Creation prompt](prompts/create-pitch-deck.md) · [Creation workflow](workflows/create.md) · [Agent instructions](AGENTS.md) · [Stable release](https://github.com/jagdeepisb/eqwitty-create-pitch-deck/releases/latest)

## Get started

Copy the [creation prompt](prompts/create-pitch-deck.md) into an AI agent with access to this repository. Attach the materials you have permission to share, describe the audience and state the decision you want to support. Use an exact release or commit throughout the task.

### Copy-ready invocation

```text
Create a pitch deck from my authorised materials using
https://github.com/jagdeepisb/eqwitty-create-pitch-deck/releases/latest.
Use my specified revision or resolve the latest stable release
to an exact commit. If unavailable, disclose standalone mode.
Read prompts/create-pitch-deck.md at that revision and follow
the complete creation method. My audience and decision: [details].
Distinguish evidence, assumptions and fictional examples.
Deliver an editable PPTX, PDF and chart inputs where supported,
disclose missing evidence, tools and unperformed checks.
```

| Starting point | What the method does |
| :--- | :--- |
| Business idea or concept | Develop a working thesis, identify assumptions and design an appropriate concept-stage presentation. |
| Existing business documents | Organize evidence, financials and research into an investor narrative. |
| Operating business | Reconcile the figures, explain the economics, traction, financing and material risks. |
| Fictional exercise | Build a clearly labeled example without presenting invented information as fact. |

## Method



| Area | Reference |
| :--- | :--- |
| Business and evidence | [Operating protocol](handbook/01-operating-protocol.md) · [Business evidence](handbook/02-business-evidence.md) |
| Economics and finance | [Business-model routing](handbook/04-business-models.md) · [Financial integrity](handbook/05-finance.md) |
| Narrative | [Slide architecture](handbook/03-slide-architecture.md) · [Editorial method](handbook/06-editorial.md) · [Slide craft](handbook/11-slide-craft.md) |
| Art direction | [Visual system](handbook/07-visual-system.md) · [Data visualization](handbook/08-data-visualization.md) · [Design components](handbook/12-design-components.md) |
| Production | [Presentation engineering](handbook/09-production.md) · [Delivery](handbook/13-pitch-delivery.md) · [Creation checklist](handbook/10-review.md) |
| Tools | [Data contract](schema/README.md) · [Local renderer](runtime/README.md) · [Research register](research/SOURCES.md) |

## Try the local example

```sh
python -m pip install -r requirements.txt
python runtime/deck.py validate render-spec fixtures/fictional.json
python runtime/deck.py render fixtures/fictional.json output/example
python -m unittest discover -s tests -v
```

This fictional eight-slide fixture exercises editable native charts and standard slide layouts. Optional PDF export requires LibreOffice. It is a mechanics example, not a showcase client deck.

## Scope

The toolkit creates new presentations and includes basic creation quality checks. It does not provide an existing-deck diagnostic scorecard or an arbitrary-deck editing engine. No hosted service, API key, provider-specific plugin or other repository is required. File generation depends on the agent and available tools. Rendered files are drafts until reviewed; no claim of guaranteed fundraising readiness or independent expert calibration is made.

## Verification

The [initial acceptance record](release/acceptance.md) documents the synthetic tests and their limitations. The release workflow repeats validation on the exact release commit.

[Release requirements](RELEASE.md)

## Licensing

Original methodology, educational content, prompts and instructional templates use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Original code, scripts and automated tests use [MIT](LICENSES/MIT.txt). All rights reserved for Eqwitty branding, logos and visual identity. Fonts and other third-party material retain their own terms.

See the [licensing guide](LICENSE.md) for attribution and mixed files, and [notices](NOTICE.md) for credits and third-party rights.


Do not publish confidential inputs in repository issues, pull requests or CI.

---

**eqwitty.** · [tryeqwitty.com](https://tryeqwitty.com)

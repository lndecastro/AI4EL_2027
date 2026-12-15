# AI for Everyday Life — 2027 Edition

FGCU AI Academy · Dendritic Institute for Human-Centered AI and Data Science · Florida Gulf Coast University

Author: Leandro de Castro, Ph.D.

The applied program of the FGCU AI Academy. Nine modules and a capstone: six modules are shared whole with [AI Literacy 2027](https://github.com/lndecastro/AI_Literacy_2027), each followed by an AI4EL practice page, and three applied modules are AI4EL's own.

**Internal source.** This book is the single source used to build the AI4EL Canvas course, slides, videos and assignments. It is published publicly for now, as a start and test, and will be unpublished later.

**Book (temporary):** https://lndecastro.github.io/AI4EL_2027/

## Structure

| Group | Pages |
| --- | --- |
| Start Here | `intro.md`, `shared/getting_started.md` |
| Understanding AI | `shared/generative_ai.md` + `practice_genai.md`, `shared/responsible_ai.md` + `practice_ethics.md` |
| Working with AI | `shared/prompt_engineering.md` + `practice_prompting.md`, `shared/context_engineering.md` + `practice_context.md` |
| Everyday AI | `productivity.md`, `everyday_decisions.md` |
| Delegating to AI | `shared/agentic_ai.md` + `practice_agents.md` + `shared/case_agentic.md` |
| Creating with AI | `creative_partner.md` |
| Choosing Your Tools | `shared/foundation_models_tools.md` + `practice_tools.md` |
| Capstone | `capstone.md` |
| Resources | `shared/landscape_snapshot.md`, `activity_bank.md`, `literacy_links.md` |

All pages are in `book/`. Module order is set in `book/_toc.yml`.

## Shared modules

Files in `book/shared/` are **generated**. `scripts/stage_shared.py` copies them from the AI Literacy repository, always from the latest version on `main`, together with every image and data file they reference. It renumbers each shared module's title for AI4EL and extracts the agentic case study. Never edit `book/shared/`; change the AI Literacy source and re-stage.

## Build locally

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/stage_shared.py --source ../AI_Literacy_2027   # or omit --source to clone the pinned release
jupyter-book build book --all -W -n --keep-going
```

Open `book/_build/html/index.html` in a browser.

## Build and publish

Every push to `main` stages the shared modules, builds the book strictly and publishes it to GitHub Pages through `.github/workflows/deploy.yml`. Other branches and pull requests build a downloadable preview. A weekly scheduled run rebuilds the book so it picks up AI_Literacy_2027 changes even when AI4EL itself has not changed. To unpublish, follow the note at the top of the workflow file. See `CONTRIBUTING.md` for editing rules and `MIGRATION.md` for where each first-edition section goes.

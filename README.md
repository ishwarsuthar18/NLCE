# NLCE — Natural Language Command Executor

NLCE turns plain English into PowerShell and Git commands. Preview a command with `--dry-run` or review it before it runs.

![NLCE terminal demo](https://raw.githubusercontent.com/ishwarsuthar18/NLCE/main/docs/nlce-demo.gif)

[Visit the NLCE website](https://nlce-web.vercel.app/) · [nlce-cli on PyPI](https://pypi.org/project/nlce-cli/) · [Watch the demo](https://github.com/ishwarsuthar18/NLCE/blob/main/docs/nlce-demo.mp4) · [Report an issue](https://github.com/ishwarsuthar18/NLCE/issues)

## Install

With Python 3.12 or later and Git installed, run this in PowerShell.

```powershell
pip install nlce-cli
```

Then add your Gemini API key (free tier is enough):

```powershell
nlce config set-key
```

NLCE prompts for your key and stores it in `%APPDATA%\NLCE\.env`. You can get a free key at [aistudio.google.com](https://aistudio.google.com/app/apikey) if you don't have one yet.

---

## What it actually does

When you type a request, NLCE first checks if it matches a built-in deterministic workflow (things like `git status`, listing files, creating a file). If it does, it runs that directly - no API call needed.

If it doesn't match a built-in, it asks Gemini to produce a structured execution plan. That plan gets validated against a strict schema, checked against a local policy layer, and then either runs with your approval or silently if you've enabled autonomy mode.

Nothing fancy goes to Gemini. It only sees your request text, the repo name, current git state, and a list of supported action types. It never sees your file contents, `.env` values, tokens, or actual diffs. Keeping that context narrow is intentional.

Every run gets logged locally to `%APPDATA%\NLCE\history.db` with secrets stripped out.

## Architecture

<div align="center">
  <img src="https://raw.githubusercontent.com/ishwarsuthar18/NLCE/main/docs/nlce-architecture.svg"
       alt="NLCE Architecture"
       width="100%" />
</div>



---

## Things you can do with it

```powershell
# find stuff
nlce "list all python files"
nlce "list all files modified today"

# git, without remembering the flags
nlce "git status"
nlce "push my current branch"
nlce "commit my changes with message fix navbar bug"

# ask questions
nlce "what does git rebase do?"

# create files
nlce "create src/components/Button.js"

# see the plan before committing to it
nlce "commit my changes" --dry-run

# review what ran
nlce history --last 10
```

`--dry-run` is worth using the first few times. It prints exactly what would execute without actually running anything.

---

## On safety

The thing that made this tricky to build was keeping the LLM useful without letting it become a general-purpose shell that can do anything it wants. NLCE handles this with a few hard rules:

- Everything goes through an allowlist. Arbitrary commands don't run.
- Deletion, force-push, encoded PowerShell, `.env` access, remote downloads, and package installs are blocked at the policy layer - not negotiable, not configurable.
- Gemini never sees sensitive context. It gets the minimum needed to make a plan.
- Every action is logged locally with secrets redacted.

If you want NLCE to skip the approval prompt for safe operations, you can turn on autonomy mode per-repo:

```powershell
nlce "create src/utils/date.py" --autonomy git
```

Even then, anything destructive or involving protected branches stays blocked.

---

## Requirements

- Windows with PowerShell
- Python 3.12 or later
- Git
- A Gemini API key - [get one free here](https://aistudio.google.com/app/apikey)

---

## Contributing

If something's broken or you want to add a workflow, fork the repo and open a PR against `main`. Keep the change tight and add tests for anything behavioral. Run these before you push:

```powershell
uv run pytest -q
uv run ruff check src tests scripts
uv run mypy
```

Don't commit `.env` files, API keys, or `history.db`. The `.gitignore` covers most of this already.

---

## License

MIT

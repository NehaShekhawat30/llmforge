# Release checklist

Steps for cutting an LLMForge release. Nothing here is automated yet;
work through it in order and check items off in the release PR.

## Before tagging

- [ ] All release PRs merged to `main`, in stack order.
- [ ] `python -m compileall -q llmforge` passes.
- [ ] Lightweight suite passes: `python -m unittest discover -s tests`
- [ ] End-to-end smoke test with a small model:
      `python examples/quickstart.py`
- [ ] Version bumped in `llmforge/_version.py` (single source of truth;
      `pyproject.toml` reads it dynamically).
- [ ] `CHANGELOG.md` updated: move Unreleased notes under the new
      version with the release date.
- [ ] Wheel builds and installs cleanly in a fresh venv:
      `python -m build` (or `pip wheel .`), then install the wheel with
      `--no-deps` and run `llmforge --version` and `llmforge doctor`.

## PyPI name — read this first

The `llmforge` name on PyPI is already taken by an unrelated placeholder
package (v0.0.1, by Anik Mallick), so `pip install llmforge` does **not**
install this project. Do not tell users to run it.

Options, in order of preference:

1. Publish under a ZandrixAI-scoped name, e.g. `zandrix-llmforge`
   (check availability on PyPI first — a name that looks free in search
   can still be reserved or blocked by similarity rules). The import
   package and CLI stay `llmforge`; only the distribution name in
   `pyproject.toml` (`[project] name`) changes.
2. Ask the current owner about transferring the `llmforge` name, or file
   a PEP 541 name-transfer request if the placeholder stays abandoned.
   This is slow and not guaranteed — do not block a release on it.

Whichever name is chosen, update the README install section in the same
release so the documented command actually installs this project.

## Publishing (once a name is settled)

- [ ] Create a PyPI account for ZandrixAI with 2FA enabled.
- [ ] Prefer Trusted Publishing (OIDC) from GitHub Actions over API
      tokens: add a publish workflow and register the publisher on PyPI.
      Note this needs the workflow-file permission fix below.
- [ ] First upload to TestPyPI, install from there in a clean venv, run
      `llmforge doctor` and the quickstart example.
- [ ] Upload to PyPI, verify `pip install <name>` in a clean venv.
- [ ] Tag the release (`vX.Y.Z`), create the GitHub release with the
      changelog section as notes, attach the wheel + sdist.

## Repository settings (one-time, manual)

These cannot be done from code; a repo admin does them in Settings:

- [ ] Grant the automation GitHub App permission to modify workflow
      files, then land the fixed CI workflows (the current ones are
      gated on `github.repository == 'llmforge/llmforge'` and never run
      on `ZandrixAI/llmforge`).
- [ ] Upload the social preview image (Settings → General → Social
      preview; 1280×640 PNG/JPG under 1 MB).
- [ ] Add repository topics (suggested list is in the Phase 3 PR).
- [ ] Set the repo description and homepage/docs URL.
- [ ] Enable Discussions if we want a Q&A channel before promoting.

## After release

- [ ] Announce only once install + quickstart are verified from PyPI.
- [ ] Watch issues for first-run failures; `llmforge doctor --json`
      output is the first thing to ask for.

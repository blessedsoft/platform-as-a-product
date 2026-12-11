# Northstar Platform Product Proposal & Prototype

This repository contains the assignment proposal and a working prototype for a small internal developer platform.

## Deliverables

- [`docs/screenshots/`](docs/screenshots/) - captured evidence of the golden path running.

- [`proposal.md`](proposal.md) — platform product proposal covering context, personas, golden paths, metrics, roadmap, and team.
- [`scripts/create_service.py`](scripts/create_service.py) — the golden-path service generator.
- [`docs/demo.md`](docs/demo.md) — end-to-end demonstration steps and expected output.
- [`docs/demo.svg`](docs/demo.svg) — visual overview of the generated developer experience.

## Run the golden path

From the repository root:

```cmd
python scripts\create_service.py payments-api --output generated
python generated\payments-api\app.py
```

In another terminal:

```cmd
curl.exe http://localhost:8000/health
curl.exe http://localhost:8000/
curl.exe http://localhost:8000/metrics
```

The generator uses only the Python standard library. A generated service can be tested with:

```cmd
python -m unittest discover -s generated\payments-api\tests
```

The generated GitHub Actions workflow provides CI on every push and pull request,
then builds and publishes a versioned Docker image to GHCR when `main` is updated.

The output directory is intentionally ignored by Git so the prototype can be run repeatedly without polluting the repository.

---
name: llm-inference-engines-directory
description: Curated, machine-readable directory and pure-stdlib CLI for discovering, filtering, and exporting LLM inference engines across high-throughput serving, local apps, libraries, embedded runtimes, and OpenAI-compatible gateways.
---

# llm-inference-engines-directory

Query, filter, export, and regenerate a curated catalog of LLM serving engines, local inference runtimes, WebGPU/embedded libraries, and OpenAI-compatible routers using a zero-dependency Python 3.10+ CLI (`engine-dir`).

## Guardrails

- Keep runtime code strictly pure-stdlib with zero third-party dependencies and zero vendored upstream code.
- Record verified upstream links (`repo` or `homepage`), hardware device flags (`gpu`, `cpu`), OpenAI API compatibility, SPDX/proprietary licenses, and quantization format notes in `data.py`.
- Regenerate `README.md` via `python3 main.py generate` whenever `data.py` or `report.py` changes so `README.md` matches `report.generate()`.
- Use continuous `0-100` Analog Confidence, Signal Strength, and Contention terminology when referencing connected epistemic memory and policy analysis ecosystems.

## CLI Workflow

1. List all inference engines or filter by category, OpenAI compatibility, or CPU/GPU support:
   `python3 main.py list` or `python3 main.py list --openai --gpu`
2. Search across names, organizations, languages, quantization formats, and tags:
   `python3 main.py search fp8`
3. Export machine-readable JSON or CSV snapshots:
   `python3 main.py export --format json > engines.json`
4. Regenerate `README.md` and run unit tests:
   `python3 main.py generate && python3 -m pytest -q`

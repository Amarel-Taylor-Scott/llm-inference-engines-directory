# Contributing

This is a curated directory of public **LLM inference engines**. Listings are
pointers to upstream projects (name, org, attributes, links) — no third-party
code is vendored.

## Add or update an entry

1. Edit [`data.py`](data.py) — add an `Engine(...)` with accurate org, category,
   language, device support, OpenAI-compatibility, license, and quant note.
   Cite public docs; omit anything you can't verify rather than guessing.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the project.

## Quality bar

- Use `proprietary` for closed products; record the actual OSS license otherwise.
- `python main.py generate` must leave `README.md` unchanged in CI.

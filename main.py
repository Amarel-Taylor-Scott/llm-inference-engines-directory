"""LLM Inference Engines Directory — CLI.

Search, filter, and export a curated registry of LLM inference engines, and
regenerate the README from it.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from __version__ import __version__
from data import ENGINES, Category, Engine


def _matches(e: Engine, query: str) -> bool:
    q = query.lower()
    hay = " ".join([e.name, e.org, e.category.value, e.language,
                    e.license, e.quant, " ".join(e.tags)]).lower()
    return q in hay


def _to_dict(e: Engine) -> dict:
    out = asdict(e)
    out["category"] = e.category.value
    out["tags"] = list(e.tags)
    return out


def _print_table(engines: list[Engine]) -> None:
    if not engines:
        print("No engines matched.")
        return
    width = max(len(e.name) for e in engines)
    for e in sorted(engines, key=lambda e: (e.category.value, e.name.lower())):
        oai = "✅" if e.openai_compatible else "  "
        dev = ("G" if e.gpu else "-") + ("C" if e.cpu else "-")
        print(f"{oai} [{dev}] {e.name.ljust(width)}  {e.org:<26} [{e.category.label}]")


def cmd_list(args: argparse.Namespace) -> int:
    engines = list(ENGINES)
    if args.category:
        engines = [e for e in engines if e.category.value == args.category]
    if args.openai:
        engines = [e for e in engines if e.openai_compatible]
    if args.cpu:
        engines = [e for e in engines if e.cpu]
    if args.gpu:
        engines = [e for e in engines if e.gpu]
    _print_table(engines)
    print(f"\n{len(engines)} engine(s).")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    engines = [e for e in ENGINES if _matches(e, args.query)]
    _print_table(engines)
    print(f"\n{len(engines)} match(es) for {args.query!r}.")
    return 0


def cmd_categories(_: argparse.Namespace) -> int:
    counts: dict[str, int] = {}
    for e in ENGINES:
        counts[e.category.label] = counts.get(e.category.label, 0) + 1
    width = max(len(k) for k in counts)
    for label in sorted(counts):
        print(f"{label.ljust(width)}  {counts[label]}")
    print(f"\n{len(counts)} categories, {len(ENGINES)} engines.")
    return 0


def cmd_stats(_: argparse.Namespace) -> int:
    oai = sum(1 for e in ENGINES if e.openai_compatible)
    print(f"engines:           {len(ENGINES)}")
    print(f"openai-compatible: {oai}")
    print(f"gpu:               {sum(1 for e in ENGINES if e.gpu)}")
    print(f"cpu:               {sum(1 for e in ENGINES if e.cpu)}")
    print(f"categories:        {len({e.category for e in ENGINES})}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    rows = [_to_dict(e) for e in ENGINES]
    if args.format == "json":
        print(json.dumps(rows, indent=2))
    else:
        import csv
        cols = ["name", "org", "category", "language", "openai_compatible",
                "gpu", "cpu", "self_host", "license", "quant", "repo", "homepage"]
        w = csv.writer(sys.stdout)
        w.writerow(cols)
        for r in rows:
            w.writerow([r.get(c, "") for c in cols])
    return 0


def cmd_generate(_: argparse.Namespace) -> int:
    from report import generate
    readme = Path(__file__).parent / "README.md"
    readme.write_text(generate() + "\n", encoding="utf-8")
    print(f"Wrote {readme} ({len(ENGINES)} engines).")
    return 0


def cmd_version(_: argparse.Namespace) -> int:
    print(f"llm-inference-engines-directory {__version__}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="engine-dir", description="LLM Inference Engines Directory CLI")
    p.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command")

    pl = sub.add_parser("list", help="List engines")
    pl.add_argument("--category", choices=[c.value for c in Category])
    pl.add_argument("--openai", action="store_true", help="Only OpenAI-compatible")
    pl.add_argument("--cpu", action="store_true", help="Runs on CPU")
    pl.add_argument("--gpu", action="store_true", help="Runs on GPU")
    pl.set_defaults(func=cmd_list)

    ps = sub.add_parser("search", help="Search name/org/quant/tags")
    ps.add_argument("query")
    ps.set_defaults(func=cmd_search)

    sub.add_parser("categories", help="List categories + counts").set_defaults(func=cmd_categories)
    sub.add_parser("stats", help="Registry statistics").set_defaults(func=cmd_stats)

    pe = sub.add_parser("export", help="Export the registry")
    pe.add_argument("--format", choices=["json", "csv"], default="json")
    pe.set_defaults(func=cmd_export)

    sub.add_parser("generate", help="Regenerate README.md").set_defaults(func=cmd_generate)
    sub.add_parser("version", help="Print version").set_defaults(func=cmd_version)
    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if not getattr(args, "command", None):
        parser.print_help()
        sys.exit(0)
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()

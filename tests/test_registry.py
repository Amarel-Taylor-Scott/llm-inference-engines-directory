"""Registry integrity + CLI smoke tests (pure stdlib, no network)."""

from __future__ import annotations

import json

import data
import report
import main as cli


def test_registry_nonempty():
    assert len(data.ENGINES) >= 20


def test_unique_names():
    names = [e.name for e in data.ENGINES]
    assert len(names) == len(set(names)), "duplicate names"


def test_every_entry_has_link_and_fields():
    for e in data.ENGINES:
        assert e.repo or e.homepage, f"{e.name} has no repo/homepage"
        assert isinstance(e.category, data.Category)
        assert e.org.strip() and e.language.strip() and e.license.strip()


def test_report_generates_markdown():
    md = report.generate()
    assert md.startswith("<!-- AUTO-GENERATED")
    assert "# ⚙️ LLM Inference Engines Directory" in md
    for label in {e.category.label for e in data.ENGINES}:
        assert f"### {label}" in md


def test_export_json_roundtrips():
    rows = [cli._to_dict(e) for e in data.ENGINES]
    back = json.loads(json.dumps(rows))
    assert len(back) == len(data.ENGINES)
    assert all("name" in r and "category" in r for r in back)


def test_cli_parser_builds():
    parser = cli.build_parser()
    ns = parser.parse_args(["list", "--openai", "--cpu"])
    assert ns.func is cli.cmd_list and ns.openai and ns.cpu
    ns = parser.parse_args(["search", "vllm"])
    assert ns.func is cli.cmd_search

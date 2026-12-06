#!/usr/bin/env python3
"""Validate Marketing Engineering research records and generate registers.

Functional design: every step is a pure function from immutable inputs to new values;
I/O happens only at the edges (load, write, exit). Run from the repository root:

    python3 tools/validate.py            # validate and regenerate registers
    python3 tools/validate.py --check    # validate only, no writes
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from functools import reduce
from itertools import chain
from pathlib import Path
from typing import Iterable, Mapping, Sequence

import yaml

ROOT = Path(__file__).resolve().parent.parent

SOURCE_TYPES = frozenset("""peer-reviewed meta-analysis systematic-review replication preprint
book company-filing company-statement founder-interview original-artifact dataset
independent-journalism trade-press agency-case-study social-post third-party-tracker
government repository other""".split())
VERIFICATION = frozenset("""verified-primary verified-secondary partially-verified
unverified-recall unavailable contradicted""".split())
CONFIDENCE = frozenset("very-low low medium high".split())
QUALITY = frozenset("ABCDE")
INDEPENDENCE = frozenset("independent affiliated self-reported".split())
EVIDENCE_KINDS = frozenset("""observation source-reported-claim inference model-output
literature-finding""".split())
HY_STATUS = frozenset("proposed active supported rejected superseded withdrawn".split())
EX_STATUS = frozenset("proposed active blocked completed cancelled".split())

SOURCE_REQUIRED = ("id", "title", "url", "accessed", "source_type", "quality",
                   "verification", "confidence")
EVIDENCE_REQUIRED = ("id", "claim", "kind", "sources", "confidence")

EXAMPLE_FILES = frozenset({"methodology/record-conventions.md"})
ID_REF = re.compile(r"\b(?:SRC|EV)-[A-Z]{2}-\d{3,}\b|\bHY-ME-2026-[A-Z0-9-]*\d\b|\bEX-ME-2026-\d{3}\b")


@dataclass(frozen=True)
class Issue:
    where: str
    message: str


# ---------- loading (edge) ----------

def load_yaml_lists(folder: Path) -> tuple[tuple[str, dict], ...]:
    def entries(path: Path) -> Iterable[tuple[str, dict]]:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or []
        return ((str(path.relative_to(ROOT)), dict(item)) for item in data if isinstance(item, dict))
    return tuple(chain.from_iterable(map(entries, sorted(folder.glob("*.yaml")))))


def front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    return dict(yaml.safe_load(parts[1]) or {}) if text.startswith("---") and len(parts) == 3 else {}


def load_records(folder: Path, pattern: str) -> tuple[tuple[str, dict], ...]:
    return tuple((str(p.relative_to(ROOT)), front_matter(p)) for p in sorted(folder.glob(pattern)))


# ---------- pure checks ----------

def missing_fields(where: str, rec: Mapping, required: Sequence[str]) -> tuple[Issue, ...]:
    return tuple(Issue(where, f"{rec.get('id', '?')}: missing '{f}'")
                 for f in required if rec.get(f) in (None, ""))


def enum_issue(where: str, rec: Mapping, field: str, allowed: frozenset) -> tuple[Issue, ...]:
    value = rec.get(field)
    return () if value is None or str(value) in allowed else (
        Issue(where, f"{rec.get('id', '?')}: {field}='{value}' not in {sorted(allowed)}"),)


def duplicate_ids(records: Sequence[tuple[str, Mapping]]) -> tuple[Issue, ...]:
    def step(acc: tuple[frozenset, tuple[Issue, ...]], item: tuple[str, Mapping]):
        seen, issues = acc
        rid = item[1].get("id")
        return (seen | {rid}, issues + ((Issue(item[0], f"duplicate id {rid}"),) if rid in seen else ()))
    return reduce(step, records, (frozenset(), ()))[1]


def check_source(item: tuple[str, Mapping]) -> tuple[Issue, ...]:
    where, rec = item
    return (missing_fields(where, rec, SOURCE_REQUIRED)
            + enum_issue(where, rec, "source_type", SOURCE_TYPES)
            + enum_issue(where, rec, "verification", VERIFICATION)
            + enum_issue(where, rec, "confidence", CONFIDENCE)
            + enum_issue(where, rec, "quality", QUALITY)
            + enum_issue(where, rec, "independence", INDEPENDENCE))


def check_evidence(known: frozenset, unverified: frozenset) -> callable:
    def check(item: tuple[str, Mapping]) -> tuple[Issue, ...]:
        where, rec = item
        refs = tuple(chain(rec.get("sources") or (), rec.get("supports") or (),
                           rec.get("contradicts") or (), rec.get("qualifies") or ()))
        dangling = tuple(Issue(where, f"{rec.get('id')}: unresolved reference {r}")
                         for r in refs if r not in known)
        recall_only = bool(rec.get("sources")) and all(s in unverified for s in rec.get("sources"))
        overclaim = ((Issue(where, f"{rec.get('id')}: rests only on unverified-recall sources "
                                   f"but confidence is {rec.get('confidence')}"),)
                     if recall_only and rec.get("confidence") in ("medium", "high") else ())
        model_support = ((Issue(where, f"{rec.get('id')}: model-output may qualify but not support a hypothesis"),)
                         if rec.get("kind") == "model-output" and rec.get("supports") else ())
        return (missing_fields(where, rec, EVIDENCE_REQUIRED) + model_support
                + enum_issue(where, rec, "kind", EVIDENCE_KINDS)
                + enum_issue(where, rec, "confidence", CONFIDENCE)
                + dangling + overclaim)
    return check


def check_markdown_refs(known: frozenset, paths: Iterable[Path]) -> tuple[Issue, ...]:
    def refs(path: Path) -> tuple[Issue, ...]:
        found = frozenset(ID_REF.findall(path.read_text(encoding="utf-8")))
        return tuple(Issue(str(path.relative_to(ROOT)), f"unresolved reference {r}")
                     for r in sorted(found - known))
    return tuple(chain.from_iterable(map(refs, paths)))


# ---------- rendering (pure) ----------

def cell(value) -> str:
    text = ", ".join(map(str, value)) if isinstance(value, (list, tuple)) else str(value if value is not None else "")
    return text.replace("|", "\\|").replace("\n", " ")


def table(headers: Sequence[str], rows: Iterable[Sequence]) -> str:
    head = "| " + " | ".join(headers) + " |\n|" + "---|" * len(headers) + "\n"
    return head + "".join("| " + " | ".join(map(cell, r)) + " |\n" for r in rows)


def source_register(sources: Sequence[tuple[str, Mapping]]) -> str:
    rows = sorted((tuple(s.get(k, "") for k in ("id", "title", "source_type", "independence", "quality",
                                                 "verification", "confidence", "published", "url"))
                   for _, s in sources), key=lambda r: r[0])
    return ("# Source register\n\nGenerated by `tools/validate.py`; edit `data/sources/*.yaml`.\n\n"
            f"Total sources: {len(rows)}\n\n"
            + table(("ID", "Title", "Type", "Independence", "Quality", "Verification", "Confidence",
                     "Published", "URL"), rows))


def evidence_register(evidence: Sequence[tuple[str, Mapping]]) -> str:
    rows = sorted((tuple(e.get(k, "") for k in ("id", "kind", "claim", "sources", "supports",
                                                 "contradicts", "qualifies", "confidence"))
                   for _, e in evidence), key=lambda r: r[0])
    return ("# Evidence register\n\nGenerated by `tools/validate.py`; edit `data/evidence/*.yaml`.\n\n"
            f"Total evidence records: {len(rows)}\n\n"
            + table(("ID", "Kind", "Claim", "Sources", "Supports", "Contradicts", "Qualifies",
                     "Confidence"), rows))


def hypothesis_index(hyps: Sequence[tuple[str, Mapping]], evidence: Sequence[tuple[str, Mapping]]) -> str:
    def tally(hid: str) -> tuple[int, int, int]:
        count = lambda field: sum(1 for _, e in evidence if hid in (e.get(field) or ()))
        return count("supports"), count("contradicts"), count("qualifies")
    rows = tuple((h.get("id"), h.get("title"), h.get("status"), h.get("confidence"),
                  h.get("validation", "none"), *tally(h.get("id"))) for _, h in hyps)
    return ("# Hypothesis register\n\nGenerated by `tools/validate.py` from `registers/hypotheses/`. "
            "Evidence counts are counts of linked records, not weights.\n\n"
            + table(("ID", "Title", "Status", "Confidence", "Validation", "Supporting EV", "Contradicting EV",
                     "Qualifying EV"), rows))


def experiment_register(exps: Sequence[tuple[str, Mapping]]) -> str:
    rows = tuple((e.get("id"), e.get("title"), e.get("status"), e.get("tests_hypotheses"),
                  e.get("max_cash_budget_usd"), e.get("requires_authorization"), w) for w, e in exps)
    return ("# Experiment register\n\nGenerated by `tools/validate.py` from `experiments/`. "
            "All experiments require owner authorization before execution.\n\n"
            + table(("ID", "Title", "Status", "Tests", "Max cash (USD)", "Requires", "File"), rows))


# ---------- main (edge) ----------

def main(argv: Sequence[str]) -> int:
    sources = load_yaml_lists(ROOT / "data/sources")
    evidence = load_yaml_lists(ROOT / "data/evidence")
    hyps = load_records(ROOT / "registers/hypotheses", "HY-*.md")
    exps = load_records(ROOT / "experiments", "EX-*.md")
    known = frozenset(chain((r.get("id") for _, r in sources), (r.get("id") for _, r in evidence),
                            (r.get("id") for _, r in hyps), (r.get("id") for _, r in exps)))
    unverified = frozenset(r.get("id") for _, r in sources
                           if r.get("verification") in ("unverified-recall", "unavailable"))
    md_paths = tuple(p for p in ROOT.rglob("*.md")
                     if ".git" not in p.parts and p.parent.name != "registers"
                     and p.relative_to(ROOT).as_posix() not in EXAMPLE_FILES)
    issues = (duplicate_ids(tuple(chain(sources, evidence, hyps, exps)))
              + tuple(chain.from_iterable(map(check_source, sources)))
              + tuple(chain.from_iterable(map(check_evidence(known, unverified), evidence)))
              + tuple(chain.from_iterable(enum_issue(w, r, "status", HY_STATUS) for w, r in hyps))
              + tuple(chain.from_iterable(enum_issue(w, r, "status", EX_STATUS) for w, r in exps))
              + check_markdown_refs(known, md_paths))
    if "--check" not in argv:
        (ROOT / "registers/source-register.md").write_text(source_register(sources), encoding="utf-8")
        (ROOT / "registers/evidence-register.md").write_text(evidence_register(evidence), encoding="utf-8")
        (ROOT / "registers/experiment-register.md").write_text(experiment_register(exps), encoding="utf-8")
        (ROOT / "registers/hypothesis-register.md").write_text(hypothesis_index(hyps, evidence), encoding="utf-8")
    print("\n".join(f"{i.where}: {i.message}" for i in issues) or "OK")
    print(f"sources={len(sources)} evidence={len(evidence)} hypotheses={len(hyps)} experiments={len(exps)} issues={len(issues)}")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

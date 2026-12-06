#!/usr/bin/env python3
"""Recompute evidence links in hypothesis front matter from data/evidence/*.yaml.

Pure transformation: (hypothesis text, evidence index) -> new hypothesis text.
Only the `supporting_evidence`, `contradicting_evidence` and `qualifying_evidence`
front-matter lines are rewritten; everything else is preserved byte-for-byte.

    python3 tools/sync_hypotheses.py
"""
from __future__ import annotations

import re
from collections.abc import Mapping, Sequence
from itertools import chain
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FIELDS = (("supports", "supporting_evidence"), ("contradicts", "contradicting_evidence"),
          ("qualifies", "qualifying_evidence"))


def load_evidence(folder: Path) -> tuple[Mapping, ...]:
    return tuple(chain.from_iterable((yaml.safe_load(p.read_text(encoding="utf-8")) or ())
                                     for p in sorted(folder.glob("*.yaml"))))


def links_for(hid: str, evidence: Sequence[Mapping], relation: str) -> tuple[str, ...]:
    return tuple(sorted(e["id"] for e in evidence if hid in (e.get(relation) or ())))


def set_field(text: str, field: str, values: Sequence[str]) -> str:
    line = f"{field}: [{', '.join(values)}]"
    pattern = re.compile(rf"^{field}:.*$", re.MULTILINE)
    head, sep, body = text.partition("\n---\n")
    new_head = pattern.sub(line, head) if pattern.search(head) else head + "\n" + line
    return new_head + sep + body


def sync(text: str, evidence: Sequence[Mapping]) -> str:
    hid = re.search(r"^id:\s*(\S+)", text, re.MULTILINE).group(1)
    return reduce_fields(text, hid, evidence)


def reduce_fields(text: str, hid: str, evidence: Sequence[Mapping]) -> str:
    from functools import reduce
    return reduce(lambda acc, f: set_field(acc, f[1], links_for(hid, evidence, f[0])), FIELDS, text)


def main() -> None:
    evidence = load_evidence(ROOT / "data/evidence")
    paths = sorted((ROOT / "registers/hypotheses").glob("HY-*.md"))
    updates = tuple((p, sync(p.read_text(encoding="utf-8"), evidence)) for p in paths)
    tuple(p.write_text(t, encoding="utf-8") for p, t in updates)
    print(f"synced {len(updates)} hypotheses against {len(evidence)} evidence records")


if __name__ == "__main__":
    main()

---
id: DEC-ME-2026-002
title: Keep Echelon-confidential strategy out of the public research repository
status: adopted
decided: 2026-12-06
decided_by: research-agent
scope: methodology
---

# DEC-ME-2026-002: Public/private boundary

## Context

This repository is public. A private owner strategy record exists for the program. The
Knowledge Store research recorded an incident in which private repository names were
pushed to a public branch and remained in history.

## Decision

- Public research uses only public sources, public Echelon repositories and anonymized or
  hypothetical portfolio examples.
- The private strategy record is read for direction only; its contents, budgets,
  priorities and product plans are not reproduced here.
- Echelon-specific confidential recommendations are not written to this repository. Where
  they would be needed, the public report states the generic recommendation and records
  an owner decision requirement for a private memo (ODR-01).
- Supporting repositories are read-only; proposed changes are written as requirement
  proposals in `requirements/`.

## Consequences

Some synthesis answers (e.g. "what should Echelon do first") are stated as generic
recommendations for a portfolio organization. Portfolio-specific prioritization requires
the owner to authorize a private write location.

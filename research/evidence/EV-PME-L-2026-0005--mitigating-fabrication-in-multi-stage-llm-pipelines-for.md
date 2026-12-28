---
id: EV-PME-L-2026-0005
title: "Mitigating Fabrication in Multi-Stage LLM Pipelines for Hiring"
research_area: professional-marketing-engineering
evidence_type: primary
source_title: "Mitigating Fabrication in Multi-Stage LLM Pipelines for Hiring"
source_author: "Hiroko Takano"
source_publisher: "arXiv"
source_uri: "https://arxiv.org/abs/2608.26171"
source_date: "2026-09-16"
retrieved: 2026-12-28
created_by_agent: pme-ai
source_kind: working-paper
verification: full-text
confidence: medium
supports: [HY-PME-2026-0002]
contradicts: []
qualifies: [HY-PME-2026-0007]
related_theories: []
tags: [pme, stream-l]
provenance:
  contributions:
    EXE-20261228T190106657Z-150ccac8:
      operations: [created]
      at: 2026-12-28T19:24:26.490Z
      actor:
        kind: agent
        id: anthropic/claude-code
        provider: anthropic
        model: unknown
        runtime: claude-code
---

# Mitigating Fabrication in Multi-Stage LLM Pipelines for Hiring

Report citation keys: L-05, M-25

## Evidence summary

Outputs with at least one unsupported claim: automated 96.7%, guardrail 50.0%, human checkpoint 75.0%; density fell 86% and 59%; reviewer removed 54.5% of qualifier drops and new unsupported claims; newer model baseline 90.0%.

## Source provenance

- **Method:** controlled benchmark with three conditions
- **Population:** synthetic resumes and job descriptions
- **Sample size:** 180 runs; 10 resumes, 2 job descriptions
- **Verification:** full-text. The agent opened the source itself.

## Limitations

Single reviewer, one main generation model, synthetic English data, judge validated on 20 items; combined condition not tested

## Potential biases

Sole author was also the reviewer

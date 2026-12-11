# QHT Lab Community Edition

## Quran-Inspired Evidence-Based Reasoning Framework

![Version](https://img.shields.io/badge/version-0.1.0--alpha-orange)
![Python](https://img.shields.io/badge/Python-3.14-blue)
![Tests](https://img.shields.io/badge/tests-25%20passed-brightgreen)
![Execution](https://img.shields.io/badge/execution-offline-blue)
![Dependencies](https://img.shields.io/badge/runtime%20dependencies-zero-brightgreen)
![Status](https://img.shields.io/badge/status-experimental-orange)

> Verify before acting. Reason with evidence. Abstain when knowledge is insufficient.

---

## Overview

QHT Lab Community Edition is an experimental Python framework for evidence-based reasoning, explainable decision-making, mandatory policy enforcement, and auditable computational processes.

Originally developed within the Quran-Inspired Halal Trading Laboratory, the framework draws methodological inspiration from principles of verification, accountability, justice, responsible resource management, and avoiding unjustified decisions.

This standalone Community Edition focuses on reusable reasoning infrastructure rather than financial execution.

The framework investigates not only what a computational system can do, but also what it should refuse to do, why it should refuse, and how its decisions can be verified.

---

## Core Features

- Evidence identity and admission.
- Evidence verification and contradiction detection.
- Proposition evaluation.
- Grounded logical inference.
- Circular inference detection.
- Knowledge sufficiency evaluation.
- Mandatory policy gates.
- Explainable decision routing.
- Cryptographic audit-event integrity checks.
- Resource budget management.
- Execution boundary management.
- Offline synthetic validation.

The framework is designed to abstain when required evidence or mandatory conditions are insufficient.

---

## Methodological Inspiration

The project distinguishes religious teachings from engineering interpretations and empirical scientific evidence.

| Reference | Methodological inspiration |
|---|---|
| Quran 49:6 | Verification of information |
| Quran 17:36 | Knowledge before action |
| Quran 4:135 | Justice and objectivity |
| Quran 59:18 | Reflection and accountability |
| Quran 3:159 | Consultation and deliberation |

These references inspire research principles.

They do not establish the correctness, religious compliance, financial profitability, or predictive capability of a computational system.

The Quran is not a financial price prediction algorithm.

---

## Architecture

```text
Evidence
    |
    v
Evidence Admission and Verification
    |
    v
Proposition Evaluation
    |
    v
Grounded Logical Inference
    |
    v
Knowledge Sufficiency
    |
    v
Mandatory Policy Gates
    |
    v
Decision Routing
    |
    v
Audit and Accountability
```

Resource management and execution boundaries provide additional controls across the research architecture.

The diagram represents a conceptual responsibility flow rather than a guarantee of production-ready integration.

### Components

| Module | Responsibility |
|---|---|
| core | Contracts and contextual validation |
| evidence | Evidence identity and admission |
| reasoning | Propositions, inference and knowledge sufficiency |
| policy | Mandatory gates and policy inventory |
| decision | Decision routing |
| audit | Audit events and commitment verification |
| orchestration | Resource budgets and pipeline coordination |

---

## Repository Structure

```text
qht-lab-community/
|
+-- src/
|   +-- qht/
|       +-- audit/
|       |   +-- commitment.py
|       |   +-- events.py
|       |
|       +-- core/
|       |   +-- context.py
|       |   +-- contracts.py
|       |
|       +-- decision/
|       |   +-- routing.py
|       |
|       +-- evidence/
|       |   +-- admission.py
|       |   +-- identity.py
|       |
|       +-- orchestration/
|       |   +-- budget.py
|       |   +-- pipeline.py
|       |
|       +-- policy/
|       |   +-- gates.py
|       |   +-- inventory.py
|       |
|       +-- reasoning/
|           +-- inference.py
|           +-- propositions.py
|           +-- sufficiency.py
|
+-- tests/
|   +-- unit/
|       +-- test_offline_mvp_003.py
|       +-- test_offline_mvp_004.py
|
+-- README.md
```

---

## Requirements

- Python 3.14.
- Python standard library.
- No brokerage account.
- No market-data API key.
- No external financial dataset.
- No GPU requirement.

No third-party runtime dependencies were identified in the selected modules.

Python 3.14 was used for the initial standalone validation.

Compatibility with other Python versions has not yet been independently verified.

---

## Running the Tests

From the repository root, execute:

```bash
python -I -B -c "import sys,unittest; from pathlib import Path; sys.path.insert(0,str(Path('src').resolve())); r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.discover('tests/unit',pattern='test_offline_mvp_*.py')); sys.exit(0 if r.wasSuccessful() else 1)"
```

No brokerage credentials or external financial data are required for these synthetic tests.

---

## Initial Validation Results

The initial standalone developer validation was completed on December 11, 2026.

| Metric | Result |
|---|---:|
| Python modules | 14 |
| Test files | 2 |
| Test cases | 25 |
| Passed | 25 |
| Failed | 0 |
| Errors | 0 |
| Skipped | 0 |
| Execution time | 0.431 seconds |

### Validated Scenarios

The selected tests cover:

- Complete evidence admission.
- Missing verification responses.
- Signed proposition support.
- Missing evidence.
- Conflicting evidence.
- Grounded inference.
- Circular inference.
- Knowledge sufficiency.
- Mandatory gate evaluation.
- Invalid gate context.
- Input binding mismatch.
- Policy inventory validation.
- Decision routing.
- Material integrity.
- Audit receipt validation.
- Tampered audit history.
- Resource budget boundaries.
- Inference depth boundaries.
- Circular resource graphs.

These results represent local developer validation.

They do not establish comprehensive security assurance, independent scientific validation, or production readiness.

---

## Intended Applications

QHT Lab Community Edition may be useful for research into:

- Experimental reasoning systems.
- Explainable artificial intelligence architectures.
- Deterministic reasoning.
- Evidence-driven software engineering.
- Ethical constraint enforcement.
- Decision-support infrastructure.
- Auditable computational processes.
- Educational Python projects.
- Islamic FinTech research prototypes.

The framework does not require an external large language model.

---

## Project Boundaries

This Community Edition does not include:

- Live trading.
- Broker integration.
- Market-data acquisition.
- Investment recommendations.
- Financial portfolio execution.
- Operational Shariah screening certification.
- Private financial datasets.
- Guaranteed autonomous decision-making.
- Profitability claims.

The original private QHT Lab research repository is maintained separately.

---

## Security and Research Principles

The project prioritizes:

1. Evidence before confidence.
2. Verification before decision.
3. Security before execution.
4. Accountability before action.
5. Justified abstention before unsupported decisions.
6. Controlled correction before repetition.

Missing or contradictory evidence must not automatically be treated as confirmation.

A successful test does not establish correctness under every possible condition.

---

## Development Status

QHT Lab Community Edition is an experimental alpha-stage research framework.

Current release target:

```text
Version:             0.1.0-alpha
Language:            Python
Execution:           Offline research
Financial execution: Not included
Production status:   Not certified
```

Interfaces and architectural assumptions may change.

Independent technical review and constructive feedback are welcome.

---

## Support the Project

If you find this project useful, consider:

- Starring the repository.
- Sharing the project with developers and researchers.
- Reporting reproducible issues.
- Providing constructive technical feedback.
- Supporting its continued availability through [GitHub Sponsors](https://github.com/sponsors/migogamesstudio), once the sponsorship profile is approved and active.

Sponsorship does not purchase investment advice, financial returns, religious certification, or guaranteed future development.

---

## Disclaimer

This software is provided for research, engineering, and educational purposes.

It is not a financial advisory service, trading system, religious authority, or production-certified decision engine.

Religious inspiration must be distinguished from empirical scientific evidence and independently validated engineering conclusions.

Users are responsible for independently evaluating the software's suitability, correctness, security, and applicable legal requirements.

---

## Author

**Rachid Attia**

Independent Software Developer and Researcher.

Morocco — Established in 2026.

---

## License

QHT Lab Community Edition is licensed under the [Apache License 2.0](LICENSE). This license applies to the Community Edition; the original private research repository remains separate.

---

## Final Principle

**Truth before prediction.**

**Verification before decision.**

**Evidence before confidence.**

**Accountability before execution.**

---

**QHT Lab Community Edition**

Quran-Inspired Evidence-Based Reasoning Framework

Copyright (c) 2026 Rachid Attia

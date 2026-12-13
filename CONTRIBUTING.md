# Contributing to TRIADIC

Thank you for your interest in TRIADIC. Contributions should improve mathematical clarity, computational reliability, reproducibility, or scientific visualization.

## Before proposing a change

1. Open an issue describing the mathematical or computational problem.
2. State the relevant definitions, conventions, and assumptions.
3. Identify whether the contribution is a proof, numerical experiment, visualization, or software improvement.
4. Avoid presenting conjectures as established results.

## Development setup

```bash
python -m pip install -e ".[dev,visualization,notebooks]"
pytest
ruff check .
```

## Mathematical contributions

Every new mathematical object should document:
- its underlying set or space;
- its operations or transformations;
- its axioms and assumptions;
- known relationships to established structures;
- proofs or counterexamples for claimed properties.

## Computational contributions

- Include deterministic tests where possible.
- State numerical tolerances explicitly.
- Keep visualization code separate from mathematical core functions.
- Include a minimal reproducible example.
- Document units, basis ordering, and conventions.

## MATLAB contributions

MATLAB implementations should state required toolboxes, MATLAB release compatibility, input conventions, and expected output. Where possible, include a Python comparison test or reference result.

## Pull requests

Use focused pull requests with descriptive titles. Include test results and explain any change in mathematical behavior.

# Computational Methodology

## Separation of concerns

The reusable mathematical core belongs in `src/triadic/`. Scripts in `simulations/` provide experiment entry points. Notebooks support exploration and reporting; they should not become the only location of core algorithms.

## Experiment record

Each experiment should record:

1. Research question.
2. Mathematical definitions and assumptions.
3. Parameters and units.
4. Numerical method.
5. Software versions.
6. Validation identities or reference cases.
7. Results and limitations.

## Validation hierarchy

- Unit tests for deterministic functions.
- Property tests for algebraic identities.
- Comparison against analytical solutions.
- Cross-implementation comparison (Python/MATLAB).
- Sensitivity analysis for numerical parameters.
- Independent review of mathematical interpretation.

## Visualization

Plots should include labels, units, legends, and parameter descriptions. Animations should document frame rate, time step, coordinate conventions, and whether interpolation is visual-only or part of the numerical method.

## Data management

Generated results belong under `results/`. Large datasets should not be committed without a clear reason. Record generation scripts and metadata alongside published outputs.

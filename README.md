<div align="center">

# TRIADIC

### Computational Algebra & Mathematical Physics Laboratory

**Exploring algebraic structures, geometric transformations, and multidimensional state systems.**

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![MATLAB](https://img.shields.io/badge/MATLAB-compatible-orange?logo=mathworks&logoColor=white)](https://www.mathworks.com/products/matlab.html)
[![Tests](https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white)](https://pytest.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

</div>

---

## Overview

TRIADIC is an open computational research environment for exploring mathematical structures and their connections to geometry, transformations, and mathematical physics.

The project combines analytical formulation, numerical experimentation, symbolic computation, and scientific visualization. Python is the primary implementation environment; MATLAB is maintained as a complementary environment for numerical analysis, matrix-based methods, and simulation workflows.

The repository is designed to keep mathematical models independent from visualization and application layers. This separation makes experiments easier to test, reproduce, extend, and compare across implementations.

## Research areas

| Area | Scope |
|---|---|
| Algebraic systems | Finite operations, algebraic properties, and candidate structures |
| Geometry and symmetry | Coordinate systems, geometric configurations, and invariants |
| Quaternion methods | 3D rotations, composition, and orientation representations |
| Quantum representations | Angular momentum operators and finite-dimensional state spaces |
| Computational experiments | Numerical validation, reproducible notebooks, and visualization |

## Research principles

- **Formal definitions first.** Every proposed structure must specify its carrier set, operations, and assumptions.
- **Distinguish analogy from equivalence.** Similar diagrams or cardinalities do not establish an algebraic or physical equivalence.
- **Validate computationally.** Numerical results are checked against analytical identities and documented tolerances.
- **Reproducibility.** Experiments should expose parameters, dependencies, and execution instructions.
- **Cross-platform methods.** Python and MATLAB implementations should use clearly documented conventions and comparable test cases.

## Repository status

This repository begins as a research scaffold. Its initial modules provide reference implementations and validation tests for selected mathematical objects. They do not establish a new algebra, physical theory, or experimentally validated model.

## Quick start

### 1. Clone the repository

```bash
git clone https://github.com/<YOUR-USERNAME>/TRIADIC.git
cd TRIADIC
```

### 2. Create an environment

Python 3.11 or newer is recommended.

```bash
python -m venv .venv
```

Activate it:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# Linux / macOS
source .venv/bin/activate
```

### 3. Install the project

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev,visualization]"
```

For notebook workflows:

```bash
python -m pip install -e ".[notebooks]"
```

### 4. Run the tests

```bash
pytest
```

### 5. Run an example

```bash
python simulations/geometry/ternary_configuration.py
python simulations/rotations/quaternion_rotation.py
python simulations/quantum/spin_one_operators.py
```

## Project structure

```text
TRIADIC/
├── .github/workflows/       # Continuous integration
├── docs/                    # Theory, methods, and experiment protocols
├── matlab/                  # Complementary MATLAB implementations
├── notebooks/               # Exploratory and reproducible notebooks
├── paper/                   # Manuscripts, bibliography, and figures
├── results/                 # Generated outputs (not source of truth)
├── simulations/             # Runnable experiment entry points
├── src/triadic/              # Reusable Python package
│   ├── algebra/
│   ├── geometry/
│   ├── quaternions/
│   ├── quantum/
│   └── visualization/
└── tests/                   # Automated validation
```

## Initial computational modules

### Ternary state labels

A finite set of three labels is provided as a modeling primitive. Labels are not, by themselves, a number system or an algebra. Operations must be specified separately and their properties verified.

### Three-direction geometry

A planar configuration of three unit vectors separated by 120 degrees is used to study rotational symmetry and vector identities.

### Quaternion rotations

The quaternion module uses the scalar-first convention:

\[
q = (w, x, y, z)
\]

Unit quaternions represent 3D rotations. Vector rotation is performed by quaternion conjugation:

\[
v' = q(0,\mathbf{v})q^{-1}
\]

### Spin-1 operators

The quantum module provides dimensionless spin-1 matrices in the ordered basis \((|+1\rangle, |0\rangle, |-1\rangle)\). The implementation is validated against Hermiticity, commutation relations, and the quadratic Casimir identity.

## Python and MATLAB

Python is the primary package and test environment. MATLAB implementations are provided as parallel reference scripts where appropriate.

The two environments should document:
- coordinate and basis ordering;
- angle units;
- quaternion component ordering;
- normalization conventions;
- numerical tolerances;
- expected outputs.

MATLAB scripts can be run from the repository root or by adding the `matlab/` directory to the MATLAB path.

## Reproducibility and numerical conventions

Unless a module specifies otherwise:
- angles are expressed in radians;
- quaternion components are ordered scalar-first: `[w, x, y, z]`;
- vectors are represented as column vectors in mathematical documentation;
- quantum spin matrices are dimensionless unless explicitly multiplied by \(\hbar\);
- floating-point identities are checked with explicit tolerances.

## Documentation

- [Research scope and roadmap](docs/RESEARCH_SCOPE.md)
- [Mathematical conventions](docs/MATHEMATICAL_CONVENTIONS.md)
- [Computational methodology](docs/COMPUTATIONAL_METHODOLOGY.md)
- [Experiment protocol](docs/EXPERIMENT_PROTOCOL.md)
- [MATLAB guide](matlab/README.md)
- [Contribution guidelines](CONTRIBUTING.md)

## Current limitations

TRIADIC is an exploratory computational project. A three-element set, a three-dimensional vector space, and a three-dimensional complex Hilbert space are different mathematical objects. The project treats these distinctions explicitly.

No new physical effect or independent algebraic system is claimed. Any proposed extension must be defined axiomatically, compared with established structures, and supported by proofs or reproducible computational evidence.

## Citation

A citation record will be added as the project develops. Until a stable research release exists, please cite the repository URL and the specific commit used.

## License

Released under the MIT License. See [LICENSE](LICENSE).

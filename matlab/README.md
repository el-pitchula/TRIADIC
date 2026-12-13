# MATLAB implementations

MATLAB is a complementary implementation environment. The initial scripts mirror selected reference experiments from the Python package.

## Requirements

The scripts use base MATLAB functionality. No specialized toolbox is required for the initial examples.

## Run

From MATLAB, set the repository root as the current folder, then run:

```matlab
run("matlab/geometry/threefold_configuration.m")
run("matlab/rotations/quaternion_rotation.m")
run("matlab/quantum/spin_one_operators.m")
```

## Conventions

- Angles are in radians.
- Vectors are column vectors.
- Quaternion representation in the starter script is scalar-first `[w x y z]`.
- Spin matrices are dimensionless and use basis order `|+1>, |0>, |-1>`.

These scripts are reference implementations, not yet a complete MATLAB package.

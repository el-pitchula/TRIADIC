# Experiment Protocol

## EXP-001 — Threefold planar geometry

**Question:** What identities and symmetries are satisfied by three unit vectors separated by 120 degrees?

**Reference identities:**

\[
\sum_{k=0}^{2}\mathbf{u}_k=\mathbf{0}
\]

\[
\mathbf{u}_i\cdot\mathbf{u}_j=-\frac12,\quad i\ne j.
\]

**Validation:** numerical residuals should be below the stated tolerance.

## EXP-002 — Quaternion rotation

**Question:** Does quaternion conjugation reproduce the expected 3D rotation?

**Method:** construct a unit quaternion from an axis-angle pair and rotate a vector.

**Validation:** compare with Rodrigues' rotation formula or a trusted rotation-matrix implementation. Verify norm preservation.

## EXP-003 — Spin-1 operator identities

**Question:** Do the implemented dimensionless matrices satisfy the angular momentum algebra?

**Validation:**
- Hermiticity of each operator;
- commutation relations;
- eigenvalue spectrum of \(S_z\);
- quadratic Casimir identity.

## EXP-004 — Candidate finite operations

**Question:** Which algebraic properties hold for a proposed binary operation on a finite set?

**Method:** enumerate all input combinations and test each property directly.

**Important:** do not assume a natural-looking table is associative, distributive, or compatible with another operation. Report counterexamples when a property fails.

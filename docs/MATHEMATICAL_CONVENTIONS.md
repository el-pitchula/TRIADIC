# Mathematical Conventions

This document fixes conventions used across TRIADIC. Individual experiments must state deviations.

## Scalars and vectors

- Real scalars belong to \(\mathbb{R}\).
- Complex scalars belong to \(\mathbb{C}\).
- Mathematical vectors are written as column vectors.
- NumPy arrays may be one-dimensional; functions document expected shapes.

## Threefold planar configuration

The reference vectors are unit vectors at angles \(0\), \(2\pi/3\), and \(4\pi/3\), measured counterclockwise from the positive x-axis.

## Quaternions

TRIADIC uses scalar-first ordering:

\[
q = (w,x,y,z) = w + xi + yj + zk.
\]

The multiplication convention is:

\[
i^2=j^2=k^2=ijk=-1.
\]

For a unit quaternion \(q\), a 3D vector is rotated using:

\[
(0,\mathbf{v}') = q(0,\mathbf{v})q^{-1}.
\]

Angles are in radians. Quaternion multiplication is not commutative.

## Spin-1 matrices

The ordered basis is:

\[
(|+1\rangle, |0\rangle, |-1\rangle).
\]

The matrices in `triadic.quantum.spin_one` are dimensionless, i.e. they represent \(S_i/\hbar\). Therefore:

\[
[S_x,S_y]=iS_z
\]

and:

\[
S_x^2+S_y^2+S_z^2=2I_3.
\]

## Numerical tolerances

Tests use explicit tolerances. A numerical test verifies an implementation under finite precision; it does not replace an analytical proof.

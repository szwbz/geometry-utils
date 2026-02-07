"""
Constants for precise mathematical calculations in geometry utilities.

This module contains mathematical constants used for high-precision
calculations, particularly for circle area computations using the
Chudnovsky algorithm for π approximation.

The Chudnovsky algorithm is a fast method for calculating digits of π,
based on Ramanujan's π formulae. Published by the Chudnovsky brothers
in 1988, it has been used in world record π calculations.

The algorithm uses the constant 640320, which appears in the formula:
1/π = 12 Σ_{k=0}^∞ (−1)^k (6k)! (13591409 + 545140134k) / 
            ((3k)! (k!)^3 640320^(3k+3/2))

The cube root of this constant is precomputed here for efficiency
in π calculation implementations.
"""

CHUDNOVSKY_CONSTANT_CUBE_ROOT = 86.19174810605728
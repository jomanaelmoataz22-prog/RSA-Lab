from __future__ import annotations

import math
from typing import Iterable


def cf_expansion_fraction(num: int, den: int, max_terms: int | None = None) -> list[int]:
    """Return simple continued fraction coefficients [a0, a1, ...] for num / den."""
    if den == 0:
        raise ZeroDivisionError("Denominator cannot be zero.")
    if den < 0:
        num, den = -num, -den

    coeffs: list[int] = []
    while den != 0:
        if max_terms is not None and len(coeffs) >= max_terms:
            break
        q = num // den
        r = num - q * den
        coeffs.append(q)
        num, den = den, r
    return coeffs


def cf_expansion_float(x: float, max_terms: int = 25, tol: float = 1e-12) -> list[int]:
    """Return simple continued fraction coefficients for a real number x."""
    if math.isnan(x) or math.isinf(x):
        raise ValueError("Value must be finite.")

    coeffs: list[int] = []
    val = x
    for _ in range(max_terms):
        a = math.floor(val)
        coeffs.append(a)
        rem = val - a
        if abs(rem) < tol:
            break
        val = 1.0 / rem
    return coeffs


def convergents(coeffs: Iterable[int]) -> list[tuple[int, int]]:
    """Compute convergents (h_i, k_i) for continued fraction coefficients [a0, a1, ...]."""
    h_prev2, h_prev1 = 0, 1
    k_prev2, k_prev1 = 1, 0
    result: list[tuple[int, int]] = []

    for a in coeffs:
        h = a * h_prev1 + h_prev2
        k = a * k_prev1 + k_prev2
        result.append((h, k))
        h_prev2, h_prev1 = h_prev1, h
        k_prev2, k_prev1 = k_prev1, k

    return result

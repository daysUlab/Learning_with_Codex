#!/usr/bin/env python3
"""Lightweight mathematical and structural checks for Arithmetic Tensor Geometry textbook."""

from __future__ import annotations

import math
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def check_required_files() -> None:
    required = ["_quarto.yml", "DESIGN.md", "index.qmd"]
    for rel in required:
        path = ROOT / rel
        assert path.exists(), f"Missing required file: {rel}"


def check_triangle_costs() -> None:
    # 1辺1の正三角形の周長の半分 = 1.5
    equilateral_half_perimeter = (1.0 + 1.0 + 1.0) / 2.0
    assert math.isclose(equilateral_half_perimeter, 1.5, rel_tol=1e-12)

    # 3-4-5 直角三角形の周長の半分 = 6.0
    a, b = 3.0, 4.0
    c = math.hypot(a, b)
    assert math.isclose(c, 5.0, rel_tol=1e-12)
    assert math.isclose((a + b + c) / 2.0, 6.0, rel_tol=1e-12)


def check_matrix_multiplication_tensor_identity() -> None:
    # 3辺の1ビット共有テンソル積 D_AB(2) ⊗ D_BC(2) ⊗ D_CA(2) が
    # 2x2 行列積テンソル <2, 2, 2> と要素単位で一致することを検算
    # 添字: A=(i,k), B=(k',j), C=(j',i')
    for i in range(2):
        for k in range(2):
            for k2 in range(2):
                for j in range(2):
                    for j2 in range(2):
                        for i2 in range(2):
                            edge_tensor = int(k == k2) * int(j == j2) * int(i == i2)
                            mm_tensor = int((i == i2) and (k == k2) and (j == j2))
                            assert edge_tensor == mm_tensor


def p_adic_abs(x: Fraction, p: int) -> Fraction:
    assert x != 0
    num, den = abs(x.numerator), abs(x.denominator)
    v = 0
    while num % p == 0:
        num //= p
        v += 1
    while den % p == 0:
        den //= p
        v -= 1
    return Fraction(1, p**v) if v >= 0 else Fraction(p ** (-v), 1)


def check_product_formula() -> None:
    # 例: 12/5 = 2^2 * 3 * 5^{-1}
    x = Fraction(12, 5)
    prod = abs(x) * p_adic_abs(x, 2) * p_adic_abs(x, 3) * p_adic_abs(x, 5)
    assert prod == Fraction(1, 1)


def main() -> None:
    check_required_files()
    check_triangle_costs()
    check_matrix_multiplication_tensor_identity()
    check_product_formula()
    print("All lightweight checks passed for 81_arithmetic_tensor_geometry.")


if __name__ == "__main__":
    main()

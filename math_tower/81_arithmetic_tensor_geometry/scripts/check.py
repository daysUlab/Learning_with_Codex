#!/usr/bin/env python3
"""Lightweight mathematical and structural checks for Arithmetic Tensor Geometry textbook."""

from __future__ import annotations

import math
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def check_required_files() -> None:
    required = [
        "_quarto.yml",
        "DESIGN.md",
        "index.qmd",
        "chapters/01_zfc_foundations.qmd",
        "chapters/02_numbers_and_product_formula.qmd",
        "chapters/03_completions_and_ac.qmd",
        "chapters/04_vector_spaces_and_tensors.qmd",
        "chapters/05_matrix_multiplication_tensor.qmd",
        "chapters/06_restriction_and_asymptotic_spectrum.qmd",
        "chapters/07_configuration_tensors.qmd",
        "chapters/08_geometric_axioms_and_flatness.qmd",
        "chapters/09_formal_verification_and_spec_gaps.qmd",
        "chapters/10_two_error_poset_and_monotonicity.qmd",
        "chapters/11_liouville_bounds_and_crofton_counterexamples.qmd",
        "chapters/12_number_theory_claims_and_open_map.qmd",
    ]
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


def check_strassen_2x2() -> None:
    # 第5章: シュトラッセンの7積による 2x2 行列積の厳密一致を検算
    cases = [
        (((1, 2), (3, 4)), ((5, 6), (7, 8))),
        (((-3, 7), (2, -5)), ((4, -1), (-6, 9))),
        (
            ((Fraction(1, 2), Fraction(-3, 5)), (Fraction(7, 3), Fraction(2, 11))),
            ((Fraction(-5, 7), Fraction(4, 9)), (Fraction(11, 2), Fraction(-1, 3))),
        ),
    ]
    for ((a11, a12), (a21, a22)), ((b11, b12), (b21, b22)) in cases:
        m1 = (a11 + a22) * (b11 + b22)
        m2 = (a21 + a22) * b11
        m3 = a11 * (b12 - b22)
        m4 = a22 * (b21 - b11)
        m5 = (a11 + a12) * b22
        m6 = (a21 - a11) * (b11 + b12)
        m7 = (a12 - a22) * (b21 + b22)

        c11 = m1 + m4 - m5 + m7
        c12 = m3 + m5
        c21 = m2 + m4
        c22 = m1 - m2 + m3 + m6

        assert c11 == a11 * b11 + a12 * b21
        assert c12 == a11 * b12 + a12 * b22
        assert c21 == a21 * b11 + a22 * b21
        assert c22 == a21 * b12 + a22 * b22

    assert math.log2(7) < 2.81


def check_quantum_functional_weights() -> None:
    # 第8章: 確率重み θ = (θ1, θ2, θ3) に対する辺指数和 = 2 を検算
    weights = [
        (Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)),
        (Fraction(1, 2), Fraction(1, 2), Fraction(0, 1)),
        (Fraction(1, 6), Fraction(1, 3), Fraction(1, 2)),
    ]
    for t1, t2, t3 in weights:
        assert t1 + t2 + t3 == Fraction(1, 1)
        assert (t1 + t2) + (t2 + t3) + (t3 + t1) == Fraction(2, 1)


def rational_height(x: Fraction) -> int:
    return max(abs(x.numerator), x.denominator)


def check_height_and_diophantine_examples() -> None:
    # 第10章: 高さ関数の乗法的不等式 H(xy) <= H(x)H(y)
    x1, y1 = Fraction(2, 3), Fraction(5, 7)
    assert rational_height(x1 * y1) == rational_height(x1) * rational_height(y1)
    x2, y2 = Fraction(2, 3), Fraction(3, 4)
    assert rational_height(x2 * y2) < rational_height(x2) * rational_height(y2)

    # 第11章: sqrt(2) の連分数近似とペル方程式 |p^2 - 2q^2| = 1
    convergents = [(3, 2), (7, 5), (17, 12), (41, 29)]
    for p, q in convergents:
        assert abs(p * p - 2 * q * q) == 1
        err = abs(math.sqrt(2.0) - p / q)
        assert err > 1.0 / (3.0 * q * q)

    # 第12章: abcトリプルの品質 q(a, b, c) > 1 の検算
    q_1_8_9 = math.log(9) / math.log(6)
    q_5_27_32 = math.log(32) / math.log(30)
    assert q_1_8_9 > 1.22
    assert q_5_27_32 > 1.01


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
    check_strassen_2x2()
    check_quantum_functional_weights()
    check_height_and_diophantine_examples()
    check_product_formula()
    print("All lightweight checks passed for 81_arithmetic_tensor_geometry.")


if __name__ == "__main__":
    main()

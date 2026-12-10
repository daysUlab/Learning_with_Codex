import Mathlib

theorem decideSmall : (7 : Nat) < 10 := by
  decide

theorem fractionArithmetic : (2 : ℚ) / 3 + 1 / 6 = 5 / 6 := by
  norm_num

theorem powerArithmetic : (3 : ℤ)^4 = 81 := by
  norm_num

theorem expandSquare (a b : ℤ) :
    (a + b)^2 = a^2 + 2*a*b + b^2 := by
  ring

theorem integerBounds (n : ℤ) (h : n ≤ 5) :
    n + 2 ≤ 7 := by
  omega

theorem integerGap (n : ℤ) (h : 3 < n) :
    4 ≤ n := by
  omega

theorem linearBound (x : ℝ) (h : 2*x + 1 ≤ 7) :
    x ≤ 3 := by
  linarith

theorem squareLowerBound (x : ℝ) :
    x^2 + 1 ≥ 1 := by
  nlinarith [sq_nonneg x]

theorem aesopSwap (P Q : Prop) (h : P ∧ Q) : Q ∧ P := by
  aesop

theorem grindEquality (f : Nat → Nat) (a b c : Nat)
    (hab : a = b) (hbc : b = c) : f a = f c := by
  grind

#check Nat.add_comm
#check add_comm
#check mul_add

theorem nameExample (a b c : ℤ) :
    (a + b) + c = a + (b + c) :=
  add_assoc a b c

theorem genericSwap {A : Type} [AddCommMonoid A] (a b : A) :
    a + b = b + a :=
  add_comm a b

theorem genericSwapNat : (2 : Nat) + 3 = 3 + 2 :=
  genericSwap 2 3

theorem genericSwapInt (a b : ℤ) : a + b = b + a :=
  genericSwap a b

theorem genericRightZero {A : Type} [AddMonoid A] (a : A) :
    a + 0 = a :=
  add_zero a

theorem natSubExample : (3 : Nat) - 5 = 0 := by
  decide
theorem intSubExample : (3 : ℤ) - 5 = -2 := by
  norm_num

theorem oddSumEven (a b k l : ℤ)
    (ha : a = 2*k+1) (hb : b = 2*l+1) :
    ∃ m : ℤ, a+b = 2*m := by
  refine ⟨k+l+1, ?_⟩
  rw [ha, hb]
  ring

theorem dividesTwelve : (3 : Nat) ∣ 12 := by
  exact ⟨4, rfl⟩

theorem dividesChain (a b c : Nat) (hab : a ∣ b) (hbc : b ∣ c) :
    a ∣ c :=
  dvd_trans hab hbc

theorem gcdFortyEight : Nat.gcd 48 18 = 6 := by
  decide
theorem gcdDividesLeft (a b : Nat) : Nat.gcd a b ∣ a :=
  Nat.gcd_dvd_left a b

theorem primeSeven : Nat.Prime 7 := by
  decide
theorem notPrimeNine : ¬ Nat.Prime 9 := by
  decide

theorem largerPrime (n : Nat) : ∃ p : Nat, n < p ∧ Nat.Prime p := by
  obtain ⟨p, hp, hprime⟩ := Nat.exists_infinite_primes (n + 1)
  exact ⟨p, by omega, hprime⟩

def nonnegativeIntegers : Set ℤ := {x | 0 ≤ x}

theorem threeInNonnegative : (3 : ℤ) ∈ nonnegativeIntegers := by
  change 0 ≤ (3 : ℤ)
  norm_num

theorem fourSubsetNonnegative :
    ({x : ℤ | 4 ≤ x} : Set ℤ) ⊆ nonnegativeIntegers := by
  intro x hx
  change 4 ≤ x at hx
  change 0 ≤ x
  omega

theorem complementUnion {A B : Set ℤ} :
    (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ := by
  ext x
  change (¬ (x ∈ A ∨ x ∈ B)) ↔ (¬ x ∈ A ∧ ¬ x ∈ B)
  constructor
  · intro h
    exact ⟨fun ha => h (Or.inl ha), fun hb => h (Or.inr hb)⟩
  · intro h hab
    cases hab with
    | inl ha => exact h.1 ha
    | inr hb => exact h.2 hb

theorem imageDouble :
    (6 : ℤ) ∈ (fun x : ℤ => 2*x) '' ({x : ℤ | 0 ≤ x} : Set ℤ) := by
  refine ⟨3, ?_, ?_⟩
  · change 0 ≤ (3 : ℤ)
    norm_num
  · norm_num

theorem preimageSquare :
    (-2 : ℤ) ∈ (fun x : ℤ => x^2) ⁻¹' ({4} : Set ℤ) := by
  change (-2 : ℤ)^2 ∈ ({4} : Set ℤ)
  norm_num

theorem doubleInjective : Function.Injective (fun n : Nat => 2*n) := by
  intro a b h
  change 2 * a = 2 * b at h
  omega

theorem shiftSurjective : Function.Surjective (fun n : ℤ => n+1) := by
  intro y
  exact ⟨y-1, by ring⟩

def sameRemainderThree (a b : Nat) : Prop := a % 3 = b % 3
theorem remainderRelation : Equivalence sameRemainderThree := by
  constructor
  · intro a
    rfl
  · intro a b h
    exact h.symm
  · intro a b c hab hbc
    exact hab.trans hbc

theorem unitUnique {A : Type} [Monoid A] (e : A)
    (h : ∀ x : A, e*x = x) : e = 1 := by
  calc
    e = e*1 := (mul_one e).symm
    _ = 1 := h 1

theorem cancelWithInverse {G : Type} [Group G] (a : G) :
    a⁻¹ * a = 1 :=
  inv_mul_cancel a

theorem distributiveLaw {R : Type} [Ring R] (a b c : R) :
    a*(b+c) = a*b+a*c :=
  mul_add a b c
theorem rationalInverse : (2 : ℚ) * (1/2) = 1 := by
  norm_num

def horizontalStretch (p : ℚ × ℚ) : ℚ × ℚ := (2*p.1, p.2)
theorem stretchAdd (x y u v : ℚ) :
    horizontalStretch (x+u,y+v) =
      (2*x+2*u,y+v) := by
  unfold horizontalStretch
  apply Prod.ext
  · dsimp
    ring
  · rfl

theorem assocInGroup {G : Type} [Group G] (a b c : G) :
    (a*b)*c = a*(b*c) :=
  mul_assoc a b c

def SeqLimit (u : Nat → ℝ) (L : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ N : Nat, ∀ n : Nat, N ≤ n → |u n - L| < ε

theorem reciprocalLimit : SeqLimit (fun n => 1 / ((n : ℝ)+1)) 0 := by
  intro ε hε
  obtain ⟨N, hN⟩ := exists_nat_gt (1/ε : ℝ)
  refine ⟨N, ?_⟩
  intro n hn
  have hcast : (N : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
  have hpos : 0 < (n : ℝ)+1 := by positivity
  have hbig : 1/ε < (n : ℝ)+1 := by linarith
  have hmul := (div_lt_iff₀ hε).mp hbig
  rw [sub_zero, abs_of_nonneg (by positivity : 0 ≤ 1 / ((n : ℝ)+1))]
  apply (div_lt_iff₀ hpos).2
  simpa [mul_comm] using hmul

theorem linearEpsilonDelta (a : ℝ) :
    ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
      ∀ x : ℝ, |x-a| < δ → |(2*x+1)-(2*a+1)| < ε := by
  intro ε hε
  refine ⟨ε/2, by linarith, ?_⟩
  intro x hx
  have h := abs_lt.mp hx
  apply abs_lt.mpr
  constructor <;> linarith

theorem constantFilterLimit :
    Filter.Tendsto (fun _ : Nat => (3 : ℝ)) Filter.atTop (nhds 3) :=
  tendsto_const_nhds

theorem linearContinuous : Continuous (fun x : ℝ => 2*x+1) := by
  fun_prop

#print axioms decideSmall
#print axioms fractionArithmetic
#print axioms powerArithmetic
#print axioms expandSquare
#print axioms integerBounds
#print axioms integerGap
#print axioms linearBound
#print axioms squareLowerBound
#print axioms aesopSwap
#print axioms grindEquality
#print axioms nameExample
#print axioms genericSwap
#print axioms genericSwapNat
#print axioms genericSwapInt
#print axioms genericRightZero
#print axioms natSubExample
#print axioms intSubExample
#print axioms oddSumEven
#print axioms dividesTwelve
#print axioms dividesChain
#print axioms gcdFortyEight
#print axioms gcdDividesLeft
#print axioms primeSeven
#print axioms notPrimeNine
#print axioms largerPrime
#print axioms threeInNonnegative
#print axioms fourSubsetNonnegative
#print axioms complementUnion
#print axioms imageDouble
#print axioms preimageSquare
#print axioms doubleInjective
#print axioms shiftSurjective
#print axioms remainderRelation
#print axioms unitUnique
#print axioms cancelWithInverse
#print axioms distributiveLaw
#print axioms rationalInverse
#print axioms stretchAdd
#print axioms assocInGroup
#print axioms reciprocalLimit
#print axioms linearEpsilonDelta
#print axioms constantFilterLimit
#print axioms linearContinuous

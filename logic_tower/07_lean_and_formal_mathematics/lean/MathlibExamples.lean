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

def dieEvenFaces : Finset Nat := {2, 4, 6}
theorem dieEvenCount : dieEvenFaces.card = 3 := by
  decide

theorem dieConditional : ((1 : ℚ)/6) / (3/6) = 1/3 := by
  norm_num

theorem dieMean : ((1 : ℚ)+2+3+4+5+6)/6 = 7/2 := by
  norm_num

theorem bayesBoxes :
    ((3 : ℚ)/4 * (1/2)) / (3/4*(1/2)+1/4*(1/2)) = 3/4 := by
  norm_num

def uniformPosition (x0 v t : ℝ) : ℝ := x0 + v*t
theorem uniformPositionFour : uniformPosition 2 3 4 = 14 := by
  unfold uniformPosition
  norm_num

theorem exchangeConservesTotal (p q J : ℝ) :
    (p+J)+(q-J) = p+q := by
  ring

theorem parseOrder : (2 : Nat)+3*4 = 14 := by
  rfl
theorem parseParentheses : ((2 : Nat)+3)*4 = 20 := by
  rfl

macro "doubleBook!" t:term : term => `(($t) + ($t))
theorem macroDouble : (doubleBook! (3 : Nat)) = 6 := by
  rfl

#check (3 + 4 : Nat)
#check (3 + 4 : ℤ)

theorem fillProofHole (P Q : Prop) (p : P) (q : Q) : P ∧ Q := by
  refine ⟨p, ?_⟩
  exact q

#synth AddCommMonoid Nat
#synth AddCommMonoid ℤ

#check Lean.Expr
#check Lean.Expr.app
#check Lean.Expr.bvar

theorem kernelApplication (P Q : Prop) (f : P → Q) (p : P) : Q :=
  f p

def deltaBook : Nat := 3
theorem reduceDelta : deltaBook = 3 := by rfl
theorem reduceZeta : (let x : Nat := 3; x+1) = 4 := by rfl
theorem reduceIota : (match true with | true => 1 | false => 0) = 1 := by
  rfl

def indexThreeBook (i : Fin (1+2)) : Fin 3 := i

theorem unificationBook (P : Nat → Prop) (h : ∀ n : Nat, P n) : P 3 := by
  apply h

theorem puzzleCell (x : Nat) (h : x = 2 ∨ x = 4) (hne : x ≠ 2) :
    x = 4 := by
  cases h with
  | inl h2 => exact False.elim (hne h2)
  | inr h4 => exact h4

theorem simplifyBook (x : Nat) : 0+(x+0) = x := by
  simp only [Nat.zero_add, Nat.add_zero]

theorem normalizePolynomial (x : ℤ) : (x+1)^2 = x^2+2*x+1 := by
  ring

def checkEvenBook (n : Nat) : Bool := n % 2 == 0
theorem checkEvenSix : checkEvenBook 6 = true := by
  decide

theorem reverseTwiceBook (xs : List Nat) :
    xs.reverse.reverse = xs :=
  List.reverse_reverse xs

def sortTwoBook (a b : Int) : Int × Int :=
  if a ≤ b then (a,b) else (b,a)
theorem sortTwoOrdered (a b : Int) :
    (sortTwoBook a b).1 ≤ (sortTwoBook a b).2 := by
  unfold sortTwoBook
  split <;> omega

theorem sortTwoSum (a b : Int) :
    (sortTwoBook a b).1 + (sortTwoBook a b).2 = a+b := by
  unfold sortTwoBook
  split <;> omega

theorem sortTwoPermutation (a b : Int) :
    sortTwoBook a b = (a,b) ∨ sortTwoBook a b = (b,a) := by
  unfold sortTwoBook
  split
  · exact Or.inl rfl
  · exact Or.inr rfl

def xorBook (a b : Bool) : Bool := a != b
theorem xorSelfBook (a : Bool) : xorBook a a = false := by
  cases a <;> decide

theorem mapLengthBook (xs : List Nat) :
    (xs.map (fun n => n+1)).length = xs.length := by
  simp

theorem oddProductBook (k l : ℤ) :
    (2*k+1)*(2*l+1) = 2*(2*k*l+k+l)+1 := by
  ring
theorem oddProductCounterexample : ¬ (∃ m : ℤ, 3*5 = 2*m) := by
  intro h
  obtain ⟨m, hm⟩ := h
  omega

theorem aiOddSumFixed (k l : ℤ) :
    ∃ m : ℤ, (2*k+1)+(2*l+1) = 2*m := by
  refine ⟨k+l+1, ?_⟩
  ring

#check add_assoc
#check mul_add
#check add_mul

theorem parityPairBook (k l : ℤ) :
    (∃ m : ℤ, (2*k+1)+(2*l+1) = 2*m) ∧
    (∃ m : ℤ, (2*k+1)*(2*l+1) = 2*m+1) := by
  constructor
  · exact aiOddSumFixed k l
  · refine ⟨2*k*l+k+l, ?_⟩
    ring

theorem squareGrowthBook (n : ℤ) :
    (n+1)^2-n^2 = 2*n+1 := by
  ring

inductive TinyTy where
  | atom (n : Nat)
  | arr (a b : TinyTy)
  deriving DecidableEq, Repr

inductive TinyTm where
  | var (i : Nat)
  | lam (a : TinyTy) (body : TinyTm)
  | app (f x : TinyTm)
  deriving Repr

def tinyInfer (ctx : List TinyTy) : TinyTm → Option TinyTy
  | .var i => ctx[i]?
  | .lam a body =>
    match tinyInfer (a :: ctx) body with
    | some b => some (.arr a b)
    | none => none
  | .app f x =>
    match tinyInfer ctx f, tinyInfer ctx x with
    | some (.arr a b), some c =>
      if a = c then some b else none
    | _, _ => none

def tinyP : TinyTy := .atom 0
def tinyQ : TinyTy := .atom 1
def tinyCheck (t : TinyTm) (goal : TinyTy) : Bool :=
  match tinyInfer [] t with
  | some a => decide (a = goal)
  | none => false

def tinyIdentity : TinyTm := .lam tinyP (.var 0)
theorem tinyIdentityAccepted :
    tinyCheck tinyIdentity (.arr tinyP tinyP) = true := by
  decide

def tinyKeepFirst : TinyTm := .lam tinyP (.lam tinyQ (.var 1))
theorem tinyKeepFirstAccepted :
    tinyCheck tinyKeepFirst (.arr tinyP (.arr tinyQ tinyP)) = true := by
  decide

theorem tinyWrongTarget :
    tinyCheck tinyIdentity (.arr tinyP tinyQ) = false := by
  decide

def tinyBadApp : TinyTm := .lam tinyP (.app (.var 0) (.var 0))
theorem tinyBadAppRejected :
    tinyCheck tinyBadApp (.arr tinyP tinyP) = false := by
  decide
theorem tinyFreeVarRejected :
    tinyCheck (.var 0) tinyP = false := by
  decide

theorem tinyComparison (P Q : Prop) : P → Q → P :=
  fun p _ => p

theorem threeConsecutiveResearch (n : ℤ) :
    ∃ m : ℤ, n+(n+1)+(n+2) = 3*m := by
  refine ⟨n+1, ?_⟩
  ring

theorem fiveConsecutiveResearch (n : ℤ) :
    ∃ m : ℤ, n+(n+1)+(n+2)+(n+3)+(n+4) = 5*m := by
  refine ⟨n+2, ?_⟩
  ring

theorem twoConsecutiveCounterexample :
    ¬ (∃ m : ℤ, 1+2 = 2*m) := by
  intro h
  obtain ⟨m, hm⟩ := h
  omega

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
#print axioms dieEvenCount
#print axioms dieConditional
#print axioms dieMean
#print axioms bayesBoxes
#print axioms uniformPositionFour
#print axioms exchangeConservesTotal
#print axioms parseOrder
#print axioms parseParentheses
#print axioms macroDouble
#print axioms fillProofHole
#print axioms kernelApplication
#print axioms reduceDelta
#print axioms reduceZeta
#print axioms reduceIota
#print axioms unificationBook
#print axioms puzzleCell
#print axioms simplifyBook
#print axioms normalizePolynomial
#print axioms checkEvenSix
#print axioms reverseTwiceBook
#print axioms sortTwoOrdered
#print axioms sortTwoSum
#print axioms sortTwoPermutation
#print axioms xorSelfBook
#print axioms mapLengthBook
#print axioms oddProductBook
#print axioms oddProductCounterexample
#print axioms aiOddSumFixed
#print axioms parityPairBook
#print axioms squareGrowthBook
#print axioms tinyIdentityAccepted
#print axioms tinyKeepFirstAccepted
#print axioms tinyWrongTarget
#print axioms tinyBadAppRejected
#print axioms tinyFreeVarRejected
#print axioms tinyComparison
#print axioms threeConsecutiveResearch
#print axioms fiveConsecutiveResearch
#print axioms twoConsecutiveCounterexample

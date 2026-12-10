theorem firstSum : (2 : Nat) + 3 = 5 := by
  rfl

#eval true && false
#check (2 : Nat) + 3 = 5
theorem swapAnd (P Q : Prop) : P ∧ Q → Q ∧ P := by
  intro h
  exact And.intro h.right h.left

theorem allAddZero : ∀ n : Nat, n + 0 = n := by
  intro n
  rfl

theorem existsSum : ∃ n : Nat, n + 2 = 5 := by
  exact ⟨3, rfl⟩

theorem implicationIdentity (P : Prop) : P → P := by
  intro hp
  exact hp

theorem swapOr (P Q : Prop) : P ∨ Q → Q ∨ P := by
  intro h
  cases h with
  | inl hp => exact Or.inr hp
  | inr hq => exact Or.inl hq

theorem contradictionElim (P Q : Prop) (hp : P) (hn : ¬ P) : Q := by
  exact False.elim (hn hp)

theorem specializeThree (P : Nat → Prop) (h : ∀ n : Nat, P n) : P 3 := by
  exact h 3

theorem keepLeft (P Q : Prop) : P → Q → P := by
  intro hp _
  exact hp

theorem chainImp (P Q R : Prop) (hp : P)
    (hpq : P → Q) (hqr : Q → R) : R := by
  apply hqr
  apply hpq
  exact hp

theorem buildPair (P Q : Prop) (hp : P) (hq : Q) : P ∧ Q := by
  constructor
  · exact hp
  · exact hq

#eval Nat.gcd 48 18
#eval Nat.gcd 18 0

def twiceNat (f : Nat → Nat) (x : Nat) : Nat :=
  f (f x)

#eval twiceNat (fun x => x + 1) 3

def addCurried (a b : Nat) : Nat := a + b
def addTwo : Nat → Nat := addCurried 2

#eval addTwo 7

theorem lambdaExample : (fun x : Nat => x + 1) 3 = 4 := by
  rfl

theorem twiceExample : twiceNat (fun x => x + 1) 3 = 5 := by
  rfl

#print axioms firstSum
#print axioms swapAnd
#print axioms allAddZero
#print axioms existsSum
#print axioms implicationIdentity
#print axioms swapOr
#print axioms contradictionElim
#print axioms specializeThree
#print axioms keepLeft
#print axioms chainImp
#print axioms buildPair
#print axioms lambdaExample
#print axioms twiceExample

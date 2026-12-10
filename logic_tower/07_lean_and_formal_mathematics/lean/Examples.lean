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

theorem betaIdentity (n : Nat) : (fun x : Nat => x) n = n := by
  rfl

theorem betaConstant (a b : Nat) : (fun _ : Nat => a) b = a := by
  rfl

def ChurchNat := (Nat → Nat) → Nat → Nat
def cZero : ChurchNat := fun _ x => x
def cOne : ChurchNat := fun f x => f x
def cTwo : ChurchNat := fun f x => f (f x)
def decodeChurch (c : ChurchNat) : Nat := c (fun n => n + 1) 0

theorem churchTwoDecoded : decodeChurch cTwo = 2 := by
  rfl

def cSucc (n : ChurchNat) : ChurchNat :=
  fun f x => f (n f x)
def cThree : ChurchNat := cSucc cTwo

theorem churchSuccDecoded : decodeChurch cThree = 3 := by
  rfl

def cAdd (m n : ChurchNat) : ChurchNat :=
  fun f x => m f (n f x)

theorem churchAddDecoded : decodeChurch (cAdd cTwo cThree) = 5 := by
  rfl

def cMul (m n : ChurchNat) : ChurchNat :=
  fun f x => m (n f) x

theorem churchMulDecoded : decodeChurch (cMul cTwo cThree) = 6 := by
  rfl

def cTrueNat (a _ : Nat) : Nat := a
def cFalseNat (_ b : Nat) : Nat := b

theorem churchSelectTrue : cTrueNat 7 9 = 7 := by
  rfl

theorem churchSelectFalse : cFalseNat 7 9 = 9 := by
  rfl

def smallFactorial : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * smallFactorial n

theorem factorialThree : smallFactorial 3 = 6 := by
  rfl

#check (3 : Nat)
#check true
#check (fun x : Nat => x + 1)

def identityFor (A : Type) (x : A) : A := x

theorem identityNat : identityFor Nat 8 = 8 := by
  rfl

theorem identityBool : identityFor Bool true = true := by
  rfl

theorem proofTermIdentity (P : Prop) : P → P :=
  fun p => p

theorem applyProof (P Q : Prop) : (P → Q) → P → Q :=
  fun f p => f p

theorem composeProofTerm (P Q R : Prop) :
    (P → Q) → (Q → R) → P → R :=
  fun f g p => g (f p)

theorem composeProofTactic (P Q R : Prop) :
    (P → Q) → (Q → R) → P → R := by
  intro f g p
  exact g (f p)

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
#print axioms betaIdentity
#print axioms betaConstant
#print axioms churchTwoDecoded
#print axioms churchSuccDecoded
#print axioms churchAddDecoded
#print axioms churchMulDecoded
#print axioms churchSelectTrue
#print axioms churchSelectFalse
#print axioms factorialThree
#print axioms identityNat
#print axioms identityBool
#print axioms proofTermIdentity
#print axioms applyProof
#print axioms composeProofTerm
#print axioms composeProofTactic

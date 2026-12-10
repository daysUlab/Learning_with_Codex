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

def swapData (A B : Type) (p : A × B) : B × A :=
  (p.2, p.1)

theorem swapDataExample :
    swapData Nat Bool (3, true) = (true, 3) := by
  rfl

theorem andAsPair (P Q : Prop) : P ∧ Q → Q ∧ P :=
  fun h => ⟨h.right, h.left⟩

def sumLeftExample : Sum Nat Bool := Sum.inl 3
def sumRightExample : Sum Nat Bool := Sum.inr true

theorem orFromLeft (P Q : Prop) : P → P ∨ Q :=
  fun h => Or.inl h

def onlyUnit : Unit := ()
theorem alwaysTrueExample : True := True.intro

def fromEmpty (A : Type) (x : Empty) : A :=
  nomatch x

theorem fromFalse (P : Prop) : False → P :=
  fun h => False.elim h

theorem notBothExample (P : Prop) : ¬ (P ∧ ¬ P) :=
  fun h => h.right h.left

def sumToNat (s : Sum Nat Bool) : Nat :=
  match s with
  | .inl n => n + 1
  | .inr b => if b then 1 else 0

theorem sumLeftValue : sumToNat (Sum.inl 3) = 4 := by
  rfl

theorem sumRightValue : sumToNat (Sum.inr true) = 1 := by
  rfl

theorem eightHasHalf : ∃ k : Nat, k + k = 8 :=
  ⟨4, rfl⟩

theorem doubleNegIntro (P : Prop) : P → ¬ ¬ P :=
  fun p np => np p

theorem classicalExcludedExample (P : Prop) : P ∨ ¬ P :=
  Classical.em P

theorem classicalDoubleNeg (P : Prop) : ¬ ¬ P → P := by
  intro h
  cases Classical.em P with
  | inl p => exact p
  | inr np => exact False.elim (h np)

#check ([1, 2] : List Nat)
#check ([1, 2, 3] : List Nat)

def validIndex : Fin 3 := ⟨2, by decide⟩
theorem validIndexValue : validIndex.val = 2 := by
  rfl

def NatVec (n : Nat) := Fin n → Nat
def vec47 : NatVec 2 :=
  fun i => if i.val = 0 then 4 else 7

def vecAdd {n : Nat} (u v : NatVec n) : NatVec n :=
  fun i => u i + v i

theorem vecAddFirst : vecAdd vec47 vec47 0 = 8 := by
  rfl

def DimMatrix (r c : Nat) := Fin r → Fin c → Nat

def matrixMulTwo {r c : Nat}
    (a : DimMatrix r 2) (b : DimMatrix 2 c) : DimMatrix r c :=
  fun i j => a i 0 * b 0 j + a i 1 * b 1 j

def row23 : DimMatrix 1 2 :=
  fun _ j => if j.val = 0 then 2 else 3
def col45 : DimMatrix 2 1 :=
  fun i _ => if i.val = 0 then 4 else 5

theorem matrixProductExample :
    matrixMulTwo row23 col45 0 0 = 23 := by
  rfl

def zeroVecFor (n : Nat) : NatVec n :=
  fun _ => 0

#check zeroVecFor 3
theorem zeroVecAtOne : zeroVecFor 3 1 = 0 := by
  rfl

theorem allAddZeroTerm : ∀ n : Nat, n + 0 = n :=
  fun _ => rfl

def firstIndex (n : Nat) : Fin (n + 1) :=
  ⟨0, Nat.zero_lt_succ n⟩

theorem firstIndexValue (n : Nat) : (firstIndex n).val = 0 := by
  rfl

theorem specializeAnyPredicate (P : Nat → Prop)
    (h : ∀ n : Nat, P n) : P 0 :=
  h 0

def packedVec : Sigma NatVec := ⟨2, vec47⟩

theorem packedLength : packedVec.1 = 2 := by
  rfl

theorem packedSecondValue :
    packedVec.2 ⟨0, Nat.zero_lt_succ 1⟩ = 4 := by
  rfl

def smallNat : { n : Nat // n ≤ 4 } := ⟨3, by decide⟩

theorem smallNatValue : smallNat.val = 3 := by
  rfl

theorem smallNatBound : smallNat.val ≤ 4 :=
  smallNat.property

def halfOfEight : { k : Nat // k + k = 8 } := ⟨4, rfl⟩

theorem halfOfEightValue : halfOfEight.val = 4 := by
  rfl

theorem halfOfEightExists : ∃ k : Nat, k + k = 8 :=
  ⟨halfOfEight.val, halfOfEight.property⟩

theorem moveExists (h : ∃ k : Nat, k + k = 8) :
    ∃ n : Nat, n + n = 8 := by
  cases h with
  | intro k hk => exact ⟨k, hk⟩

noncomputable def chooseHalf (h : ∃ n : Nat, n + n = 8) : Nat :=
  Classical.choose h

theorem chooseHalfSpec (h : ∃ n : Nat, n + n = 8) :
    chooseHalf h + chooseHalf h = 8 :=
  Classical.choose_spec h

inductive LightExample where
  | red
  | blue

def lightCode (l : LightExample) : Nat :=
  match l with
  | .red => 0
  | .blue => 1

theorem blueCode : lightCode LightExample.blue = 1 := by
  rfl

inductive MyNat where
  | zero
  | succ (n : MyNat)

def myTwo : MyNat := .succ (.succ .zero)

inductive MyList (A : Type) where
  | nil
  | cons (head : A) (tail : MyList A)

inductive MyTree where
  | leaf (value : Nat)
  | branch (left right : MyTree)

def myNatToNat : MyNat → Nat
  | .zero => 0
  | .succ n => myNatToNat n + 1

theorem myTwoDecoded : myNatToNat myTwo = 2 := by
  rfl

def myAdd (a : MyNat) : MyNat → MyNat
  | .zero => a
  | .succ b => .succ (myAdd a b)

def myListLength {A : Type} : MyList A → Nat
  | .nil => 0
  | .cons _ xs => myListLength xs + 1

theorem myAddTwoTwo :
    myNatToNat (myAdd myTwo myTwo) = 4 := by
  rfl

theorem myListLengthTwo :
    myListLength (MyList.cons 4 (MyList.cons 7 MyList.nil)) = 2 := by
  rfl

#check MyNat.rec

theorem myZeroAdd (b : MyNat) : myAdd .zero b = b := by
  induction b with
  | zero => rfl
  | succ b ih =>
    change MyNat.succ (myAdd .zero b) = MyNat.succ b
    rw [ih]

inductive SizedList (A : Type) : Nat → Type where
  | nil : SizedList A 0
  | cons {n : Nat} (x : A) (xs : SizedList A n) :
      SizedList A (n + 1)

def sizedHead {A : Type} {n : Nat} :
    SizedList A (n + 1) → A
  | .cons x _ => x

theorem sizedHeadExample :
    sizedHead (SizedList.cons 9 SizedList.nil) = 9 := by
  rfl

theorem addCommExample (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem equalityReflexive (n : Nat) : n = n :=
  Eq.refl n

theorem equalityByCompute : (2 : Nat) + 2 = 4 := by
  rfl

theorem transportProperty (P : Nat → Prop) (a b : Nat)
    (h : a = b) (hp : P a) : P b :=
  h ▸ hp

theorem equalInputs (a b : Nat) (h : a = b) :
    a + 1 = b + 1 :=
  congrArg (fun n => n + 1) h

theorem pointwiseEqualNat (f g : Nat → Nat)
    (h : ∀ n : Nat, f n = g n) : f = g :=
  funext h

theorem rightZeroCompute (a : Nat) : a + 0 = a := by
  rfl

theorem leftZeroLaw (a : Nat) : 0 + a = a :=
  Nat.zero_add a

#check (3 : Nat)
#check Nat
#check Prop
#check Type

universe u
def universeIdentity {A : Type u} (a : A) : A := a

theorem universeIdentityNat : universeIdentity (8 : Nat) = 8 := by
  rfl

theorem universeIdentityType : universeIdentity Nat = Nat := by
  rfl

theorem proofIrrelevanceExample (P : Prop) (p q : P) :
    p = q := by
  rfl

def parityRel (a b : Nat) : Prop := a % 2 = b % 2

theorem parityQuotExample :
    Quot.mk parityRel 0 = Quot.mk parityRel 2 :=
  Quot.sound (show parityRel 0 2 from rfl)

theorem propositionExtExample (P Q : Prop) (h : P ↔ Q) :
    P = Q :=
  propext h

theorem practiceFirst : (3 : Nat) + 4 = 7 := by
  rfl

def plusTwoDemo (n : Nat) : Nat := n + 2

theorem plusTwoDemoThree : plusTwoDemo 3 = 5 := by
  rfl

#check plusTwoDemo
#eval plusTwoDemo 3
#print plusTwoDemo

theorem unicodeDemo (P Q : Prop) : P ∧ Q → P :=
  fun h => h.left

theorem goalReadingDemo (P : Prop) : P → P := by
  intro h
  exact h

namespace TextbookDemo
def triple (n : Nat) : Nat := n + n + n
end TextbookDemo

#check TextbookDemo.triple

def implicitIdentityDemo {A : Type} (a : A) : A := a

theorem implicitIdentityValue :
    implicitIdentityDemo (9 : Nat) = 9 := by
  rfl

#check @implicitIdentityDemo

theorem termModeDemo (P : Prop) : P → P :=
  fun h => h

theorem tacticModeDemo (P : Prop) : P → P := by
  intro h
  exact h

theorem introExactDemo (P Q : Prop) : P → Q → P := by
  intro hp _
  exact hp

theorem applyDemo (P Q R : Prop) (p : P)
    (f : P → Q) (g : Q → R) : R := by
  apply g
  apply f
  exact p

theorem constructorDemo (P Q : Prop) (p : P) (q : Q) : P ∧ Q := by
  constructor
  · exact p
  · exact q

theorem casesDemo (P Q : Prop) : P ∨ Q → Q ∨ P := by
  intro h
  cases h with
  | inl p => exact Or.inr p
  | inr q => exact Or.inl q

theorem haveShowDemo (P Q : Prop) (p : P) (f : P → Q) :
    P ∧ Q := by
  have q : Q := f p
  show P ∧ Q
  exact ⟨p, q⟩

theorem forallDemo : ∀ n : Nat, n + 0 = n := by
  intro n
  rfl

theorem existsDemo : ∃ k : Nat, k + k = 8 := by
  exact ⟨4, rfl⟩

theorem useClassicalDemo (P : Prop) (h : ¬ ¬ P) : P :=
  classicalDoubleNeg P h

theorem rflDemo (n : Nat) : n + 0 = n := by
  rfl

theorem rewriteDemo (a b : Nat) (h : a = b) :
    a + 2 = b + 2 := by
  rw [h]

theorem rewriteReverseDemo (a b : Nat) (h : a = b) :
    b + 2 = a + 2 := by
  rw [← h]

theorem calcDemo (a b c : Nat) :
    a * (b + c) = a * b + a * c :=
  Nat.mul_add a b c

theorem calcChainDemo (a b c : Nat) :
    a * (b + c) = a * c + a * b := by
  calc
    a * (b + c) = a * b + a * c := Nat.mul_add a b c
    _ = a * c + a * b := Nat.add_comm (a * b) (a * c)

theorem simpDemo (n : Nat) : (0 + n) + 0 = n := by
  simp only [Nat.zero_add, Nat.add_zero]

theorem rewriteHypDemo (a b c : Nat)
    (h1 : a = b) (h2 : b = c) : a + 1 = c + 1 := by
  rw [h1, h2]

theorem shortRewriteDemo (a b : Nat) (h : a = b) :
    a + 1 = b + 1 := by
  rw [h]

theorem explicitCongrDemo (a b : Nat) (h : a = b) :
    a + 1 = b + 1 :=
  congrArg (fun n => n + 1) h

theorem zeroAddByInduction (n : Nat) : 0 + n = n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change Nat.succ (0 + n) = Nat.succ n
    rw [ih]

theorem addAssocByInduction (a b c : Nat) :
    (a + b) + c = a + (b + c) := by
  induction c with
  | zero => rfl
  | succ c ih =>
    change Nat.succ ((a + b) + c) = Nat.succ (a + (b + c))
    rw [ih]

def sumToDemo : Nat → Nat
  | 0 => 0
  | n + 1 => sumToDemo n + (n + 1)

theorem doubleSumFormula (n : Nat) :
    2 * sumToDemo n = n * (n + 1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    calc
      2 * sumToDemo (n + 1) =
          2 * sumToDemo n + 2 * (n + 1) := by
        change 2 * (sumToDemo n + (n + 1)) =
          2 * sumToDemo n + 2 * (n + 1)
        exact Nat.mul_add 2 (sumToDemo n) (n + 1)
      _ = n * (n + 1) + 2 * (n + 1) := by rw [ih]
      _ = (n + 2) * (n + 1) := (Nat.add_mul n 2 (n + 1)).symm
      _ = (n + 1) * (n + 2) := Nat.mul_comm _ _

def bookAppend {A : Type} : MyList A → MyList A → MyList A
  | .nil, ys => ys
  | .cons x xs, ys => .cons x (bookAppend xs ys)

theorem bookAppendLength {A : Type} (xs ys : MyList A) :
    myListLength (bookAppend xs ys) =
      myListLength xs + myListLength ys := by
  induction xs with
  | nil =>
    change myListLength ys = 0 + myListLength ys
    exact (Nat.zero_add _).symm
  | cons x xs ih =>
    change myListLength (bookAppend xs ys) + 1 =
      (myListLength xs + 1) + myListLength ys
    rw [ih]
    calc
      myListLength xs + myListLength ys + 1 =
          myListLength xs + (myListLength ys + 1) :=
        Nat.add_assoc _ _ _
      _ = myListLength xs + (1 + myListLength ys) :=
        congrArg (fun k => myListLength xs + k) (Nat.add_comm _ _)
      _ = (myListLength xs + 1) + myListLength ys :=
        (Nat.add_assoc _ _ _).symm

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
#print axioms swapDataExample
#print axioms andAsPair
#print axioms orFromLeft
#print axioms alwaysTrueExample
#print axioms fromFalse
#print axioms notBothExample
#print axioms sumLeftValue
#print axioms sumRightValue
#print axioms eightHasHalf
#print axioms doubleNegIntro
#print axioms classicalExcludedExample
#print axioms classicalDoubleNeg
#print axioms validIndexValue
#print axioms vecAddFirst
#print axioms matrixProductExample
#print axioms zeroVecAtOne
#print axioms allAddZeroTerm
#print axioms firstIndexValue
#print axioms specializeAnyPredicate
#print axioms packedLength
#print axioms packedSecondValue
#print axioms smallNatValue
#print axioms smallNatBound
#print axioms halfOfEightValue
#print axioms halfOfEightExists
#print axioms moveExists
#print axioms chooseHalf
#print axioms chooseHalfSpec
#print axioms blueCode
#print axioms myTwoDecoded
#print axioms myAddTwoTwo
#print axioms myListLengthTwo
#print axioms myZeroAdd
#print axioms sizedHeadExample
#print axioms addCommExample
#print axioms equalityReflexive
#print axioms equalityByCompute
#print axioms transportProperty
#print axioms equalInputs
#print axioms pointwiseEqualNat
#print axioms rightZeroCompute
#print axioms leftZeroLaw
#print axioms universeIdentityNat
#print axioms universeIdentityType
#print axioms proofIrrelevanceExample
#print axioms parityQuotExample
#print axioms propositionExtExample
#print axioms practiceFirst
#print axioms plusTwoDemoThree
#print axioms unicodeDemo
#print axioms goalReadingDemo
#print axioms implicitIdentityValue
#print axioms termModeDemo
#print axioms tacticModeDemo
#print axioms introExactDemo
#print axioms applyDemo
#print axioms constructorDemo
#print axioms casesDemo
#print axioms haveShowDemo
#print axioms forallDemo
#print axioms existsDemo
#print axioms useClassicalDemo
#print axioms rflDemo
#print axioms rewriteDemo
#print axioms rewriteReverseDemo
#print axioms calcDemo
#print axioms calcChainDemo
#print axioms simpDemo
#print axioms rewriteHypDemo
#print axioms shortRewriteDemo
#print axioms explicitCongrDemo
#print axioms zeroAddByInduction
#print axioms addAssocByInduction
#print axioms doubleSumFormula
#print axioms bookAppendLength

theorem firstSum : (2 : Nat) + 3 = 5 := by
  rfl

#eval true && false
#check (2 : Nat) + 3 = 5
theorem swapAnd (P Q : Prop) : P ∧ Q → Q ∧ P := by
  intro h
  exact And.intro h.right h.left

#print axioms firstSum
#print axioms swapAnd

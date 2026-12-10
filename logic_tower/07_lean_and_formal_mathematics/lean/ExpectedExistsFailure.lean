def recoverWitness (h : ∃ n : Nat, n + n = 8) : Nat :=
  match h with
  | ⟨n, _⟩ => n

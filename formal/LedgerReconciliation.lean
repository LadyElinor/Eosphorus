namespace Eosphorus.LedgerReconciliation

structure Ledger where
  a : Nat
  b : Nat
  total : Nat
deriving DecidableEq, Repr

def Balanced (l : Ledger) : Prop := l.a + l.b = l.total

instance (l : Ledger) : Decidable (Balanced l) := by unfold Balanced; infer_instance

def OneRepair (observed repaired : Ledger) : Prop :=
  Balanced repaired ∧
  ((observed.a ≠ repaired.a ∧ observed.b = repaired.b ∧ observed.total = repaired.total) ∨
   (observed.a = repaired.a ∧ observed.b ≠ repaired.b ∧ observed.total = repaired.total) ∨
   (observed.a = repaired.a ∧ observed.b = repaired.b ∧ observed.total ≠ repaired.total))

instance (o r : Ledger) : Decidable (OneRepair o r) := by unfold OneRepair; infer_instance

theorem distinct_single_field_repairs :
    ∃ x a b c : Ledger, ¬ Balanced x ∧ OneRepair x a ∧ OneRepair x b ∧
      OneRepair x c ∧ a ≠ b ∧ b ≠ c ∧ a ≠ c := by
  refine ⟨⟨60, 50, 100⟩, ⟨50, 50, 100⟩, ⟨60, 40, 100⟩, ⟨60, 50, 110⟩, ?_⟩
  decide

theorem balance_does_not_identify_rows :
    ∃ a b : Ledger, Balanced a ∧ Balanced b ∧ a.total = b.total ∧ a.a ≠ b.a := by
  refine ⟨⟨60, 40, 100⟩, ⟨50, 50, 100⟩, ?_⟩
  decide

#print axioms distinct_single_field_repairs
#print axioms balance_does_not_identify_rows
end Eosphorus.LedgerReconciliation

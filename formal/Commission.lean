namespace Commission

variable {Action : Type}

/-- An instruction can narrow a commission. Each further delegation
    must still fit the original grant. -/
def delegate (grant request : Action → Prop) (a : Action) : Prop :=
  grant a ∧ request a

theorem delegation_bounded_by_grantor (grant first second : Action → Prop) (a : Action)
    (h : delegate (delegate grant first) second a) : grant a := h.1.1

theorem operator_request_not_sufficient (grant request : Action → Prop) (a : Action)
    (h : ¬ grant a) : ¬ delegate grant request a := fun ok => h ok.1

example : delegate (fun n : Nat => n ≤ 2) (fun n => n = 1) 1 := by unfold delegate; decide
example : ¬ delegate (fun n : Nat => n ≤ 2) (fun _ => True) 3 := by unfold delegate; decide

#print axioms delegation_bounded_by_grantor
#print axioms operator_request_not_sufficient
end Commission

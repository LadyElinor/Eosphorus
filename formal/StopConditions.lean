import Std

namespace Eosphorus.StopConditions

/-- Abstract predicates supplied by the reviewer, not inferred from a text. -/
def stopAny (a b : Bool) : Bool := a || b
def stopAll (a b : Bool) : Bool := a && b

theorem all_implies_any (a b : Bool) :
    stopAll a b = true → stopAny a b = true := by
  cases a <;> cases b <;> decide

theorem difference_iff_mixed (a b : Bool) :
    stopAny a b ≠ stopAll a b ↔ a ≠ b := by
  cases a <;> cases b <;> decide

theorem endpoints_not_equivalence :
    stopAny false false = stopAll false false ∧
    stopAny true true = stopAll true true ∧
    stopAny true false ≠ stopAll true false := by decide

/-- Unknown observations admit either completion, with no default falsity. -/
def compatible (obs : Option Bool) (value : Bool) : Prop :=
  obs = none ∨ obs = some value

def forced (rule : Bool → Bool → Bool) (a b : Option Bool) (result : Bool) : Prop :=
  ∀ x y, compatible a x → compatible b y → rule x y = result

theorem known_true_forces_any (b : Option Bool) :
    forced stopAny (some true) b true := by
  intro x y hx _
  rcases hx with h | h
  · cases h
  · have eq : true = x := Option.some.inj h
    subst x
    rfl

theorem known_false_rules_out_all (b : Option Bool) :
    forced stopAll (some false) b false := by
  intro x y hx _
  rcases hx with h | h
  · cases h
  · have eq : false = x := Option.some.inj h
    subst x
    rfl

theorem unknown_any_not_forced (result : Bool) :
    ¬ forced stopAny (some false) none result := by
  intro h
  have h0 := h false false (Or.inr rfl) (Or.inl rfl)
  have h1 := h false true (Or.inr rfl) (Or.inl rfl)
  have impossible : false = true := h0.trans h1.symm
  cases impossible

theorem unknown_all_not_forced (result : Bool) :
    ¬ forced stopAll (some true) none result := by
  intro h
  have h0 := h true false (Or.inr rfl) (Or.inl rfl)
  have h1 := h true true (Or.inr rfl) (Or.inl rfl)
  have impossible : false = true := h0.trans h1.symm
  cases impossible

#print axioms all_implies_any
#print axioms difference_iff_mixed
#print axioms endpoints_not_equivalence
#print axioms known_true_forces_any
#print axioms known_false_rules_out_all
#print axioms unknown_any_not_forced
#print axioms unknown_all_not_forced

end Eosphorus.StopConditions

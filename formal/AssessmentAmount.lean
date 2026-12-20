import Std

namespace Eosphorus.AssessmentAmount

/-- An assessment of one stipulated scope, unit, kind and effective version.
    Determination is supplied; it is not inferred from display or authenticated here. -/
structure Record where
  displayed : Nat
  determined : Option Nat
  deriving DecidableEq, Repr

def exact (r : Record) : Option Nat :=
  match r.determined with
  | none => none
  | some n => if r.displayed = n then some n else none

theorem pending_withholds (d : Nat) : exact ⟨d, none⟩ = none := rfl

theorem agreement_recognizes (n : Nat) : exact ⟨n, some n⟩ = some n := by
  simp [exact]

theorem discrepancy_withholds (d n : Nat) (h : d ≠ n) :
    exact ⟨d, some n⟩ = none := by simp [exact, h]

theorem no_display_only_classifier (f : Nat → Option Nat)
    (hp : f 0 = exact ⟨0, none⟩)
    (hz : f 0 = exact ⟨0, some 0⟩) : False := by
  have hp' : f 0 = none := hp.trans (pending_withholds 0)
  have hz' : f 0 = some 0 := hz.trans (agreement_recognizes 0)
  have h : (none : Option Nat) = some 0 := hp'.symm.trans hz'
  cases h

/-- Sum of a stipulated disjoint comparable roster, only if each row resolves. -/
def rowTotal : List Record → Option Nat
  | [] => some 0
  | r :: rs =>
    match exact r, rowTotal rs with
    | some n, some m => some (n + m)
    | _, _ => none

def total (complete : Bool) (rs : List Record) : Option Nat :=
  if complete then rowTotal rs else none

theorem incomplete_withholds (rs : List Record) : total false rs = none := rfl

theorem empty_complete_zero : total true [] = some 0 := rfl

theorem unresolved_head_withholds (r : Record) (rs : List Record)
    (h : exact r = none) : total true (r :: rs) = none := by
  simp [total, rowTotal, h]

theorem unresolved_member_withholds (r : Record) (rs : List Record)
    (member : r ∈ rs) (h : exact r = none) :
    rowTotal rs = none := by
  induction rs with
  | nil => simp at member
  | cons a rest ih =>
    rcases List.mem_cons.mp member with eq | inRest
    · subst a
      simp [rowTotal, h]
    · have ht := ih inRest
      cases ha : exact a <;> simp [rowTotal, ht, ha]

#print axioms pending_withholds
#print axioms agreement_recognizes
#print axioms discrepancy_withholds
#print axioms no_display_only_classifier
#print axioms incomplete_withholds
#print axioms empty_complete_zero
#print axioms unresolved_head_withholds
#print axioms unresolved_member_withholds

end Eosphorus.AssessmentAmount

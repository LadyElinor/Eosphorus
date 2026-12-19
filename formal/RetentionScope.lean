import Std

namespace Eosphorus.RetentionScope

/-- A slot identifies the exact copy, holder, content and applicable scope at
    the assessment instant. Validation of that identity occurs outside this model. -/
structure Residual where
  slot : Nat
  restricted : Bool
  verified : Bool
  deriving DecidableEq, Repr

def acceptable (allowed : List Nat) (r : Residual) : Bool :=
  decide (r.slot ∈ allowed ∧ r.restricted = true ∧ r.verified = true)

def distinctSlots : List Residual → Bool
  | [] => true
  | r :: rs => !(rs.any fun s => s.slot == r.slot) && distinctSlots rs

def closed (inventoryChecked : Bool) (allowed required : List Nat)
    (remaining : List Residual) : Bool :=
  inventoryChecked && (distinctSlots remaining &&
    (remaining.all (acceptable allowed) &&
      required.all fun slot => remaining.any fun r => r.slot == slot))

theorem acceptable_scope (allowed : List Nat) (r : Residual)
    (h : acceptable allowed r = true) :
    r.slot ∈ allowed ∧ r.restricted = true ∧ r.verified = true :=
  of_decide_eq_true h

theorem closed_residual (checked : Bool) (allowed required : List Nat)
    (rs : List Residual) (r : Residual) (hr : r ∈ rs)
    (h : closed checked allowed required rs = true) :
    r.slot ∈ allowed ∧ r.restricted = true ∧ r.verified = true := by
  simp only [closed, Bool.and_eq_true, List.all_eq_true] at h
  exact acceptable_scope allowed r (h.2.2.1 r hr)

theorem closed_requires_hold (checked : Bool) (allowed required : List Nat)
    (rs : List Residual) (slot : Nat) (hs : slot ∈ required)
    (h : closed checked allowed required rs = true) :
    ∃ r ∈ rs, r.slot = slot := by
  simp only [closed, Bool.and_eq_true, List.all_eq_true, List.any_eq_true] at h
  obtain ⟨r, hr, hm⟩ := h.2.2.2 slot hs
  exact ⟨r, hr, by simpa using hm⟩

theorem unchecked_never_closes (allowed required : List Nat) (rs : List Residual) :
    closed false allowed required rs = false := by
  rfl

def lawfulHold : List Residual := [⟨1,true,true⟩]
def exposedHold : List Residual := [⟨1,false,true⟩]

theorem same_count_different_remedy :
    lawfulHold.length = exposedHold.length ∧
    closed true [1] [1] lawfulHold = true ∧
    closed true [1] [1] exposedHold = false := by decide

theorem no_count_classifier (classify : Nat → Bool)
    (a : classify lawfulHold.length = closed true [1] [1] lawfulHold)
    (b : classify exposedHold.length = closed true [1] [1] exposedHold) : False := by
  obtain ⟨same, yes, no⟩ := same_count_different_remedy
  rw [yes] at a
  rw [no, ← same, a] at b
  cases b

theorem blanket_deletion_can_fail :
    closed true [1] [1] [] = false ∧ closed true [] [] [] = true := by decide

theorem wrong_disputed_or_duplicate :
    closed true [1] [1] [⟨2,true,true⟩] = false ∧
    closed true [1] [1] [⟨1,true,false⟩] = false ∧
    closed true [1] [1] [⟨1,true,true⟩,⟨1,true,true⟩] = false := by decide

#print axioms acceptable_scope
#print axioms closed_residual
#print axioms closed_requires_hold
#print axioms unchecked_never_closes
#print axioms same_count_different_remedy
#print axioms no_count_classifier
#print axioms blanket_deletion_can_fail
#print axioms wrong_disputed_or_duplicate
end Eosphorus.RetentionScope

import Std
set_option autoImplicit false

namespace AnswerableRecord

/-- One obligation. A revision advances on admission of material evidence.
    A finding must address the whole record through that revision. -/
structure Record where
  revision : Nat
  reviewed : Nat
  traceable : Bool
  independent : Bool
  standing : Bool
  disputed : Bool
  received : Bool
  harmOpen : Bool
  reportedSuccess : Bool

def discharged (r : Record) : Prop :=
  r.reviewed = r.revision ∧ r.traceable = true ∧ r.independent = true ∧
  r.standing = true ∧ r.disputed = false ∧ r.received = true ∧ r.harmOpen = false

def challenge (r : Record) : Record :=
  { r with revision := r.revision + 1, disputed := true }

theorem publicity (r : Record) (b : Bool) :
    discharged { r with reportedSuccess := b } ↔ discharged r := Iff.rfl

theorem no_self_certification (r : Record) (h : discharged r) :
    r.independent = true ∧ r.traceable = true ∧ r.standing = true :=
  ⟨h.2.2.1, h.2.1, h.2.2.2.1⟩

theorem reopen (r : Record) : ¬ discharged (challenge r) := by
  simp [discharged, challenge]

theorem erasing_flag_cannot_restore (r : Record) (h : discharged r) :
    ¬ discharged { challenge r with disputed := false } := by
  intro new
  have bad : r.revision = r.revision + 1 := h.1.symm.trans new.1
  exact Nat.ne_of_lt (Nat.lt_succ_self _) bad

theorem correction_leaves_harm (r : Record) (h : r.harmOpen = true) :
    ¬ discharged { r with reviewed := r.revision, disputed := false, received := true } := by
  simp [discharged, h]

theorem success_insufficient : ¬ ∀ r : Record, r.reportedSuccess = true → discharged r := by
  intro all
  have h := all ⟨1,1,true,true,true,false,false,false,true⟩ rfl
  exact Bool.false_ne_true h.2.2.2.2.2.1

example : discharged ⟨2,2,true,true,true,false,true,false,false⟩ := by
  simp [discharged]
end AnswerableRecord

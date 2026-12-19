namespace Eosphorus.ReferenceBinding

structure Record where
  id : String
  claim : String
  refId : String
deriving DecidableEq, Repr

structure Source where
  id : String
  body : String
deriving DecidableEq, Repr

def bind (r : Record) (s : Source) : Option (Record × Source) :=
  if r.refId = s.id then some (r, s) else none

theorem wrong_id_rejected (r : Record) (s : Source) (h : r.refId ≠ s.id) :
    bind r s = none := by simp [bind, h]

theorem changed_body_changes_binding (r : Record) (a b : Source)
    (ha : r.refId = a.id) (hb : r.refId = b.id) (h : a.body ≠ b.body) :
    bind r a ≠ bind r b := by
  intro e
  have eq : (r, a) = (r, b) := by
    have ee : some (r, a) = some (r, b) := calc
      some (r, a) = bind r a := by rw [bind, if_pos ha]
      _ = bind r b := e
      _ = some (r, b) := by rw [bind, if_pos hb]
    exact Option.some.inj ee
  exact h (congrArg Source.body (congrArg Prod.snd eq))

theorem record_alone_cannot_distinguish :
    ∃ (r : Record) (a b : Source),
      r.refId = a.id ∧ r.refId = b.id ∧ a.body ≠ b.body ∧ bind r a ≠ bind r b := by
  exact ⟨⟨"case", "decision", "s"⟩, ⟨"s", "approved"⟩,
    ⟨"s", "rejected"⟩, by decide, by decide, by decide, by decide⟩

#print axioms wrong_id_rejected
#print axioms changed_body_changes_binding
#print axioms record_alone_cannot_distinguish
end Eosphorus.ReferenceBinding

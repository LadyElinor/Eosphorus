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

/-- A status reported for an exact subject in one frozen register. -/
inductive ListedStatus where
  | listed | removed | context
deriving DecidableEq, BEq, Repr

structure StatusRow where
  id : String
  status : ListedStatus
deriving DecidableEq, Repr

def matchesStatus (id : String) (status : ListedStatus) (r : StatusRow) : Bool :=
  r.id == id && r.status == status

def marked (rows : List StatusRow) (id : String) (status : ListedStatus) : Bool :=
  rows.any (matchesStatus id status)

theorem status_survives_adjacent_swap (a b : StatusRow) (rest : List StatusRow)
    (id : String) (status : ListedStatus) :
    marked (a :: b :: rest) id status = marked (b :: a :: rest) id status := by
  simp only [marked, List.any_cons]
  cases ha : matchesStatus id status a <;>
    cases hb : matchesStatus id status b <;> simp [ha, hb]

def exampleListed : StatusRow := ⟨"A", .listed⟩
def exampleRemoved : StatusRow := ⟨"B", .removed⟩

/-- A positional selector fails even when the same keyed rows remain. -/
theorem same_rows_different_first :
    ([exampleListed, exampleRemoved] : List StatusRow).head? ≠
      ([exampleRemoved, exampleListed] : List StatusRow).head? ∧
    marked [exampleListed, exampleRemoved] "A" .listed = true ∧
    marked [exampleRemoved, exampleListed] "A" .listed = true := by decide

theorem absence_is_not_removal :
    marked [] "B" .listed = false ∧
    marked [exampleRemoved] "B" .listed = false ∧
    marked [] "B" .removed = false ∧
    marked [exampleRemoved] "B" .removed = true := by decide

#print axioms status_survives_adjacent_swap
#print axioms same_rows_different_first
#print axioms absence_is_not_removal

#print axioms wrong_id_rejected
#print axioms changed_body_changes_binding
#print axioms record_alone_cannot_distinguish
end Eosphorus.ReferenceBinding

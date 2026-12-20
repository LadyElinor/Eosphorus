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


/-- Canonical labels are supplied, not inferred from names or amounts. -/
structure ProceedingKey where
  authority : String
  entity : String
  instrument : String
  scope : String
deriving DecidableEq, Repr

/-- A supplied, independently classified terminal-disposition observation.
    The kind flag distinguishes a report from the terminating instrument. -/
structure TerminationObservation where
  key : ProceedingKey
  available : Nat
  instrumentObserved : Bool
deriving Repr

def terminationEvidence (key : ProceedingKey) (cutoff : Nat)
    (r : TerminationObservation) : Bool :=
  decide (r.key = key) && decide (r.available ≤ cutoff)

def instrumentEvidence (key : ProceedingKey) (cutoff : Nat)
    (r : TerminationObservation) : Bool :=
  terminationEvidence key cutoff r && r.instrumentObserved

theorem instrument_evidence_is_scoped (k : ProceedingKey) (t : Nat)
    (r : TerminationObservation) (h : r.key ≠ k) :
    instrumentEvidence k t r = false := by
  simp [instrumentEvidence, terminationEvidence, h]

theorem late_instrument_not_yet_evidence (k : ProceedingKey) (t : Nat)
    (r : TerminationObservation) (h : ¬ r.available ≤ t) :
    instrumentEvidence k t r = false := by
  simp [instrumentEvidence, terminationEvidence, h]

theorem report_not_instrument (k : ProceedingKey) (t : Nat)
    (r : TerminationObservation) (h : r.instrumentObserved = false) :
    instrumentEvidence k t r = false := by
  simp [instrumentEvidence, h]

def orderA : ProceedingKey := ⟨"board", "office", "17", "access"⟩
def orderB : ProceedingKey := ⟨"board", "office", "18", "accounts"⟩

/-- Same organization and authority; the reported disposition of A
    does not establish the instrument for A or the termination of B. -/
theorem report_and_scope_counterexample :
    terminationEvidence orderA 5 ⟨orderA, 4, false⟩ = true ∧
    instrumentEvidence orderA 5 ⟨orderA, 4, false⟩ = false ∧
    instrumentEvidence orderA 5 ⟨orderA, 5, true⟩ = true ∧
    terminationEvidence orderB 5 ⟨orderA, 5, true⟩ = false := by decide

#print axioms instrument_evidence_is_scoped
#print axioms late_instrument_not_yet_evidence
#print axioms report_not_instrument
#print axioms report_and_scope_counterexample

#print axioms status_survives_adjacent_swap
#print axioms same_rows_different_first
#print axioms absence_is_not_removal

#print axioms wrong_id_rejected
#print axioms changed_body_changes_binding
#print axioms record_alone_cannot_distinguish
end Eosphorus.ReferenceBinding

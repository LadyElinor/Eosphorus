namespace Eosphorus.ArtifactForm

inductive Finding where
  | established | checkedAbsent | unknown
  deriving DecidableEq, Repr

/-- Each entry is an already scoped component observation about a single
requested form: true = present, false = checked absent, none = unknown.
The completeness premise concerns the actual component roster. -/
def assess (complete : Bool) (components : List (Option Bool)) : Finding :=
  if components.any (fun c => c == some true) then .established
  else if complete && components.all (fun c => c == some false) then .checkedAbsent
  else .unknown

theorem checked_positive_suffices (complete : Bool) (rest : List (Option Bool)) :
    assess complete (some true :: rest) = .established := by
  simp [assess, List.any]

theorem incomplete_cannot_certify_absence (components : List (Option Bool)) :
    assess false components ≠ .checkedAbsent := by
  unfold assess
  split <;> simp

theorem unread_component_prevents_absence (rest : List (Option Bool)) :
    assess true (none :: rest) ≠ .checkedAbsent := by
  unfold assess
  split
  · decide
  · simp [List.all]

theorem mixed_packet : assess true [some false, some true] = .established := by
  decide

theorem checked_cover_only : assess true [some false] = .checkedAbsent := by
  decide

theorem incomplete_cover_only : assess false [some false] = .unknown := by
  decide

/-- Identical catalog labels are compatible with checked packets both
containing and not containing the requested document form. -/
structure Packet where
  label : String
  components : List (Option Bool)

def report (p : Packet) : Finding := assess true p.components

theorem same_label_distinct_forms :
    ∃ a b : Packet, a.label = b.label ∧
      report a = .established ∧ report b = .checkedAbsent := by
  exact ⟨⟨"order packet", [some false, some true]⟩,
    ⟨"order packet", [some false]⟩, rfl, by decide, by decide⟩

#print axioms checked_positive_suffices
#print axioms incomplete_cannot_certify_absence
#print axioms unread_component_prevents_absence
#print axioms mixed_packet
#print axioms checked_cover_only
#print axioms incomplete_cover_only
#print axioms same_label_distinct_forms

end Eosphorus.ArtifactForm

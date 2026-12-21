namespace Eosphorus.ScopedDisplay

inductive Cell where
  | outside
  | missing
  | counted (n : Nat)
  deriving DecidableEq

def display : Bool → Option Nat → Cell
  | false, _ => .outside
  | true, none => .missing
  | true, some n => .counted n

theorem outside_masks_count (n : Option Nat) :
    display false n = .outside := rfl

theorem selected_unknown_is_missing :
    display true none = .missing := rfl

theorem selected_count_preserved (n : Nat) :
    display true (some n) = .counted n := rfl

theorem outside_ne_zero (n : Option Nat) :
    display false n ≠ .counted 0 := by
  intro h
  cases h

theorem missing_ne_zero :
    display true none ≠ .counted 0 := by decide

theorem zero_requires_selection_and_observation
    (selected : Bool) (n : Option Nat)
    (h : display selected n = .counted 0) :
    selected = true ∧ n = some 0 := by
  cases selected with
  | false => cases h
  | true =>
    cases n with
    | none => cases h
    | some k =>
      have hk : k = 0 := Cell.counted.inj h
      exact ⟨rfl, congrArg some hk⟩

/-- Even perfect completeness over the selected cells is compatible with
an omitted cell. A verified roster is an external premise. -/
def selectedComplete (cells : List Cell) : Bool :=
  cells.all (fun c => match c with | .missing => false | _ => true)

theorem complete_selection_with_omission :
    selectedComplete [.counted 0, .outside] = true := rfl

/-- A toy world with each recorded match an actual event, but no
assumption that every actual event is recorded. -/
structure World where
  recorded : Nat
  actual : Nat
  sound : recorded ≤ actual

def reportWorld (w : World) : Cell := display true (some w.recorded)

theorem same_display_distinct_unobserved_counts :
    ∃ a b : World, a.actual ≠ b.actual ∧
      reportWorld a = .counted 0 ∧ reportWorld b = .counted 0 :=
  ⟨⟨0, 0, by decide⟩, ⟨0, 1, by decide⟩, by decide, rfl, rfl⟩

#print axioms outside_masks_count
#print axioms selected_unknown_is_missing
#print axioms selected_count_preserved
#print axioms outside_ne_zero
#print axioms missing_ne_zero
#print axioms zero_requires_selection_and_observation
#print axioms complete_selection_with_omission
#print axioms same_display_distinct_unobserved_counts

end Eosphorus.ScopedDisplay

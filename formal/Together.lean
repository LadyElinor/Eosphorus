import Respite

set_option autoImplicit false
namespace Eosphorus.Together
open Eosphorus.Respite

/-- The same start must work for each supplied calendar. -/
def shared (calendars : List (List Gap)) (duration : Nat) : Prop :=
  ∃ t : Nat, ∀ gs ∈ calendars, fits gs t duration = true

def pairs (calendars : List (List Gap)) (duration : Nat) : Prop :=
  ∀ a ∈ calendars, ∀ b ∈ calendars, ∃ t : Nat,
    fits a t duration = true ∧ fits b t duration = true

theorem shared_implies_pairs (cs : List (List Gap)) (d : Nat)
    (h : shared cs d) : pairs cs d := by
  obtain ⟨t, ok⟩ := h
  exact fun a ha b hb => ⟨t, ok a ha, ok b hb⟩

def latest : List Gap → Nat
  | [] => 0
  | g :: gs => max g.start (latest gs)

theorem latest_bound (gs : List Gap) (g : Gap) (mem : g ∈ gs) :
    g.start ≤ latest gs := by
  induction gs with
  | nil => contradiction
  | cons a tail ih =>
    rcases List.mem_cons.mp mem with eq | rest
    · subst g
      exact Nat.le_max_left _ _
    · exact Nat.le_trans (ih rest) (Nat.le_max_right _ _)

theorem latest_fits (gs : List Gap) (g : Gap) (d : Nat)
    (ok : fits [g] g.start d = true)
    (bound : ∀ a ∈ gs, a.start + d ≤ g.start + g.minutes)
    (mem : g ∈ gs) : fits [g] (latest gs) d = true := by
  have upper (xs : List Gap) (h : ∀ a ∈ xs, a.start + d ≤ g.start + g.minutes) :
      latest xs + d ≤ g.start + g.minutes := by
    induction xs with
    | nil => simp [fits] at ok; simp [latest]; omega
    | cons a xs ih =>
      have one := h a (by simp)
      have rest := ih (fun b hb => h b (List.mem_cons_of_mem _ hb))
      simp only [latest]
      omega
  have finish := upper gs bound
  have lower := latest_bound gs g mem
  simp [fits] at ok ⊢
  omega

/-- One continuous free interval per participant, already clipped to the
session. Self-pairs check that each person has enough time alone. -/
theorem one_interval_suffices (gs : List Gap) (d : Nat)
    (h : pairs (gs.map fun g => [g]) d) :
    shared (gs.map fun g => [g]) d := by
  refine ⟨latest gs, ?_⟩
  intro calendar mem
  obtain ⟨g,hg,rfl⟩ := List.mem_map.mp mem
  have inside (a : Gap) (ha : a ∈ gs) :
      0 < d ∧ a.start + d ≤ g.start + g.minutes := by
    obtain ⟨t, left, right⟩ := h [a] (List.mem_map.mpr ⟨a,ha,rfl⟩)
      [g] (List.mem_map.mpr ⟨g,hg,rfl⟩)
    simp [fits] at left right
    omega
  apply latest_fits gs g d _ (fun a ha => (inside a ha).2) hg
  have good := inside g hg
  simp [fits]
  omega

/-- With interruptions, each pair can have a different meeting. -/
def ab : List Gap := [⟨0,45⟩,⟨60,45⟩]
def ac : List Gap := [⟨0,45⟩,⟨120,45⟩]
def bc : List Gap := [⟨60,45⟩,⟨120,45⟩]

theorem pairs_can_miss_group : pairs [ab,ac,bc] 45 ∧ ¬shared [ab,ac,bc] 45 := by
  constructor
  · intro a ha b hb
    simp only [List.mem_cons, List.not_mem_nil, or_false] at ha hb
    rcases ha with rfl | rfl | rfl <;> rcases hb with rfl | rfl | rfl <;>
      first | exact ⟨0, by decide⟩ | exact ⟨60, by decide⟩ | exact ⟨120, by decide⟩
  · rintro ⟨t,h⟩
    have x := h ab (by simp)
    have y := h ac (by simp)
    have z := h bc (by simp)
    simp [fits, ab, ac, bc] at x y z
    omega

/-- Equal individual totals and longest stretches can hide disjoint time. -/
theorem individual_summaries_fail :
    let a : List Gap := [⟨0,30⟩]
    let b : List Gap := [⟨30,30⟩]
    usable a = usable b ∧ longest a = longest b ∧ shared [a,a] 30 ∧ ¬shared [a,b] 30 := by
  refine ⟨rfl,rfl,⟨0,?_⟩,?_⟩
  · simp [fits]
  · rintro ⟨t,h⟩
    simp [fits] at h
    omega

/-- A two-hour relief shift begins 30 minutes before the hour-long
session. Both journeys must fit inside relief. Times are relative to relief. -/
theorem journey_limit (travel : Nat) :
    (∃ start : Nat, 30 ≤ start ∧ travel ≤ start ∧
      start + 45 ≤ 90 ∧ start + 45 + travel ≤ 120) ↔ travel ≤ 37 := by
  constructor
  · rintro ⟨start, _, out, _, home⟩
    omega
  · intro short
    exact ⟨37, by omega⟩

end Eosphorus.Together
#print axioms Eosphorus.Together.latest_fits
#print axioms Eosphorus.Together.journey_limit
#print axioms Eosphorus.Together.shared_implies_pairs
#print axioms Eosphorus.Together.latest_bound
#print axioms Eosphorus.Together.one_interval_suffices
#print axioms Eosphorus.Together.pairs_can_miss_group
#print axioms Eosphorus.Together.individual_summaries_fail

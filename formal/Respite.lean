/-! CW-002. Input is a list of maximal free intervals in minutes.
Assume disjoint intervals within one window, after merging interruptions. -/
set_option autoImplicit false
namespace Eosphorus.Respite

structure Gap where
  start : Nat
  minutes : Nat
  deriving DecidableEq

def usable (gs : List Gap) := (gs.map Gap.minutes).sum

def longest : List Gap → Nat
  | [] => 0
  | g :: gs => max g.minutes (longest gs)

def fits (gs : List Gap) (atMinute duration : Nat) : Bool :=
  decide (0 < duration) && gs.any fun g =>
    decide (g.start ≤ atMinute ∧ atMinute + duration ≤ g.start + g.minutes)

def audit (record : Option (List Gap)) (start duration : Nat) : Option Bool :=
  record.map fun gs => fits gs start duration

theorem longest_bound (gs : List Gap) (g : Gap) (mem : g ∈ gs) :
    g.minutes ≤ longest gs := by
  induction gs with
  | nil => contradiction
  | cons head tail ih =>
    rcases List.mem_cons.mp mem with eq | rest
    · subst g
      exact Nat.le_max_left _ _
    · exact Nat.le_trans (ih rest) (Nat.le_max_right _ _)

theorem scheduled_needs_stretch (gs : List Gap) (start duration : Nat)
    (ok : fits gs start duration = true) : duration ≤ longest gs := by
  simp only [fits, Bool.and_eq_true, List.any_eq_true, decide_eq_true_eq] at ok
  obtain ⟨g, mem, begins, ends⟩ := ok.2
  exact Nat.le_trans (by omega : duration ≤ g.minutes) (longest_bound gs g mem)

theorem total_bound (gs : List Gap) (limit : Nat) (h : longest gs ≤ limit) :
    usable gs ≤ gs.length * limit := by
  induction gs with
  | nil => simp [usable]
  | cons g gs ih =>
    have left := Nat.le_trans (Nat.le_max_left g.minutes (longest gs)) h
    have right := ih (Nat.le_trans (Nat.le_max_right g.minutes (longest gs)) h)
    simpa [usable, Nat.succ_mul, Nat.add_comm] using Nat.add_le_add left right

/-- With k free stretches, k * (d-1) minutes could all be too short.
One more minute guarantees some stretch of length d. -/
theorem flexible_threshold (gs : List Gap) (d : Nat)
    (many : gs.length * (d - 1) < usable gs) : d ≤ longest gs := by
  apply Nat.le_of_not_lt
  intro short
  exact Nat.not_le_of_gt many (total_bound gs (d - 1) (by omega))

def early : List Gap := [⟨0,150⟩]
def late : List Gap := [⟨90,150⟩]

theorem closing_totals_lose_the_hour :
    ¬ ∃ judge : Nat → Nat → Bool, ∀ gs : List Gap,
      judge (usable gs) (longest gs) = fits gs 90 90 := by
  rintro ⟨judge, rule⟩
  have eq : fits early 90 90 = fits late 90 90 :=
    (rule early).symm.trans (rule late)
  exact (by decide : fits early 90 90 ≠ fits late 90 90) eq

/-- Positive values denote extra work. No bounds on the omitted change. -/
theorem missing_work_can_reverse (known : Int) :
    ∃ x y : Int, known + x < 0 ∧ 0 < known + y := by
  exact ⟨-known - 1, -known + 1, by omega⟩

end Eosphorus.Respite
#print axioms Eosphorus.Respite.longest_bound
#print axioms Eosphorus.Respite.scheduled_needs_stretch
#print axioms Eosphorus.Respite.total_bound
#print axioms Eosphorus.Respite.flexible_threshold
#print axioms Eosphorus.Respite.closing_totals_lose_the_hour
#print axioms Eosphorus.Respite.missing_work_can_reverse

import Std

set_option autoImplicit false
namespace Eosphorus.Delay

/-- One row per matched obligation, measured in nonnegative late slots. -/
abbrev Row := Nat × Nat

def total (f : Row → Nat) (xs : List Row) : Nat := (xs.map f).sum

def misses (f : Row → Nat) (xs : List Row) : Nat :=
  total (fun r => if f r = 0 then 0 else 1) xs

theorem monotone (f g : Row → Nat) (xs : List Row)
    (h : ∀ r ∈ xs, f r ≤ g r) :
    total f xs ≤ total g xs ∧ misses f xs ≤ misses g xs := by
  induction xs with
  | nil => exact ⟨Nat.le_refl _, Nat.le_refl _⟩
  | cons r rs ih =>
    have head := h r (by simp)
    have tail := ih (fun x hx => h x (by simp [hx]))
    unfold misses total at *
    simp only [List.map_cons, List.sum_cons]
    by_cases a : f r = 0 <;> by_cases b : g r = 0 <;> simp [a,b] <;> omega

theorem equal_if_dominated (f g : Row → Nat) (xs : List Row)
    (h : ∀ r ∈ xs, f r ≤ g r) (eq : total f xs = total g xs) :
    misses f xs = misses g xs := by
  induction xs with
  | nil => rfl
  | cons r rs ih =>
    have head := h r (by simp)
    have rest : ∀ x ∈ rs, f x ≤ g x := fun x hx => h x (by simp [hx])
    have bound := (monotone f g rs rest).1
    have sum : f r + total f rs = g r + total g rs := by simpa [total] using eq
    have same : f r = g r := by omega
    have tail := ih rest (by omega)
    simp [misses, total] at tail ⊢
    rw [same, tail]

/-- A net reduction at unchanged total lateness entails movement both ways. -/
theorem redistribution (xs : List Row)
    (eq : total Prod.fst xs = total Prod.snd xs)
    (less : misses Prod.snd xs < misses Prod.fst xs) :
    (∃ r ∈ xs, r.2 < r.1) ∧ (∃ r ∈ xs, r.1 < r.2) := by
  constructor
  · apply Classical.byContradiction
    intro h
    have le : ∀ r ∈ xs, r.1 ≤ r.2 := fun r hr =>
      Nat.le_of_not_gt (fun lt => h ⟨r, hr, lt⟩)
    exact Nat.not_le_of_gt less (monotone Prod.fst Prod.snd xs le).2
  · apply Classical.byContradiction
    intro h
    have le : ∀ r ∈ xs, r.2 ≤ r.1 := fun r hr =>
      Nat.le_of_not_gt (fun lt => h ⟨r, hr, lt⟩)
    exact (Nat.ne_of_lt less) (equal_if_dominated Prod.snd Prod.fst xs le eq.symm)

theorem marginal_cost (first second : Nat) :
    2 * (first + second) < 4 * first ↔ second < first := by omega

end Eosphorus.Delay
#print axioms Eosphorus.Delay.monotone
#print axioms Eosphorus.Delay.equal_if_dominated
#print axioms Eosphorus.Delay.redistribution
#print axioms Eosphorus.Delay.marginal_cost

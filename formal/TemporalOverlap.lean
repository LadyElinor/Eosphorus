import Std

namespace Eosphorus.TemporalOverlap

/-- Bounds on effective inclusive endpoints of one uninterrupted role. -/
structure Bounds where
  sl : Nat
  sh : Nat
  el : Nat
  eh : Nat

def Valid (a : Bounds) : Prop :=
  a.sl ≤ a.sh ∧ a.el ≤ a.eh ∧ a.sl ≤ a.eh

def Fits (a : Bounds) (s e : Nat) : Prop :=
  a.sl ≤ s ∧ s ≤ a.sh ∧ a.el ≤ e ∧ e ≤ a.eh ∧ s ≤ e

def Overlap (s e t v : Nat) : Prop := s ≤ v ∧ t ≤ e

/-- Outer bounds characterize the existence of at least one overlap. -/
theorem possible_iff (a b : Bounds) (ha : Valid a) (hb : Valid b) :
    (∃ s e t v, Fits a s e ∧ Fits b t v ∧ Overlap s e t v) ↔
      a.sl ≤ b.eh ∧ b.sl ≤ a.eh := by
  constructor
  · rintro ⟨s,e,t,v,af,bf,ov⟩
    simp only [Fits, Overlap] at af bf ov
    omega
  · intro h
    refine ⟨a.sl,a.eh,b.sl,b.eh,?_,?_,h⟩
    · simp only [Valid] at ha
      simp only [Fits]
      omega
    · simp only [Valid] at hb
      simp only [Fits]
      omega

/-- A valid completion with A strictly before B exists exactly when
    the earliest feasible A end is before the latest feasible B start. -/
theorem separation_iff (a b : Bounds) (ha : Valid a) (hb : Valid b) :
    (∃ s e t v, Fits a s e ∧ Fits b t v ∧ e < t) ↔
      max a.sl a.el < min b.sh b.eh := by
  constructor
  · rintro ⟨s,e,t,v,af,bf,h⟩
    simp only [Fits] at af bf
    simp only [Nat.max_def, Nat.min_def]
    split <;> split <;> omega
  · intro h
    refine ⟨a.sl,max a.sl a.el,min b.sh b.eh,b.eh,?_,?_,h⟩
    · simp only [Valid] at ha
      simp only [Fits, Nat.max_def]
      split <;> omega
    · simp only [Valid] at hb
      simp only [Fits, Nat.min_def]
      split <;> omega

/-- No possible separation in either direction guarantees overlap. -/
theorem guaranteed_iff (a b : Bounds) (ha : Valid a) (hb : Valid b) :
    (∀ s e t v, Fits a s e → Fits b t v → Overlap s e t v) ↔
      min b.sh b.eh ≤ max a.sl a.el ∧ min a.sh a.eh ≤ max b.sl b.el := by
  constructor
  · intro h
    constructor
    · apply Nat.le_of_not_gt
      intro hc
      obtain ⟨s,e,t,v,af,bf,sep⟩ := (separation_iff a b ha hb).mpr hc
      have hov := (h s e t v af bf).2
      omega
    · apply Nat.le_of_not_gt
      intro hc
      obtain ⟨t,v,s,e,bf,af,sep⟩ := (separation_iff b a hb ha).mpr hc
      have hov := (h s e t v af bf).1
      omega
  · intro h s e t v af bf
    constructor
    · apply Nat.le_of_not_gt
      intro bad
      have hc : max b.sl b.el < min a.sh a.eh :=
        (separation_iff b a hb ha).mp ⟨t,v,s,e,bf,af,by omega⟩
      have hn := h.2
      omega
    · apply Nat.le_of_not_gt
      intro bad
      have hc : max a.sl a.el < min b.sh b.eh :=
        (separation_iff a b ha hb).mp ⟨s,e,t,v,af,bf,by omega⟩
      have hn := h.1
      omega

/-- The same coarse observations permit both overlap and separation. -/
theorem ambiguous_window :
    Fits ⟨0,0,2,8⟩ 0 2 ∧ Fits ⟨3,7,9,9⟩ 7 9 ∧
      ¬ Overlap 0 2 7 9 ∧
    Fits ⟨0,0,2,8⟩ 0 8 ∧ Fits ⟨3,7,9,9⟩ 3 9 ∧
      Overlap 0 8 3 9 := by
  simp [Fits, Overlap]

#print axioms possible_iff
#print axioms separation_iff
#print axioms guaranteed_iff
#print axioms ambiguous_window
end Eosphorus.TemporalOverlap

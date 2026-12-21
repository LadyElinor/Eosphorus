import Std

namespace Eosphorus.BurdenTerms

/-- Stipulated terms, not a legal representation. Cash is an amount
    required now, not a witnessed transfer. It is creditable if paid. -/
structure Terms where
  face : Nat
  cash : Nat
  monitored : Bool
  deriving DecidableEq, Repr

def valid (t : Terms) : Prop := t.cash ≤ t.face
def remainder (t : Terms) : Nat := t.face - t.cash

theorem conserved_if_valid (t : Terms) (h : valid t) :
    remainder t + t.cash = t.face := by
  unfold valid at h
  unfold remainder
  omega

theorem fixed_cash_order (a b : Terms) (ha : valid a) (hb : valid b)
    (hc : a.cash = b.cash) :
    remainder a ≤ remainder b ↔ a.face ≤ b.face := by
  unfold valid at ha hb
  unfold remainder
  omega

def a : Terms := ⟨100, 10, true⟩
def b : Terms := ⟨10, 10, false⟩

theorem same_cash_different_remainder :
    a.cash = b.cash ∧ remainder a = 90 ∧ remainder b = 0 := by decide

theorem same_cash_different_monitoring :
    a.cash = b.cash ∧ a.monitored ≠ b.monitored := by decide

theorem no_cash_only_remainder (f : Nat → Nat)
    (ha : f a.cash = remainder a) (hb : f b.cash = remainder b) : False := by
  obtain ⟨hc, h1, h2⟩ := same_cash_different_remainder
  rw [h1] at ha
  rw [h2, ← hc, ha] at hb
  omega

theorem no_cash_only_monitoring (f : Nat → Bool)
    (ha : f a.cash = a.monitored) (hb : f b.cash = b.monitored) : False := by
  obtain ⟨hc, hn⟩ := same_cash_different_monitoring
  rw [← hc, ha] at hb
  exact hn hb

#print axioms conserved_if_valid
#print axioms fixed_cash_order
#print axioms same_cash_different_remainder
#print axioms same_cash_different_monitoring
#print axioms no_cash_only_remainder
#print axioms no_cash_only_monitoring
end Eosphorus.BurdenTerms

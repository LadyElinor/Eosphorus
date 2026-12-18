import Eosphorus

/-! One comparison concerns one specified good, safeguard and occasion.
The roster of affected people and the adequacy of protection are inputs. -/
set_option autoImplicit false
namespace Eosphorus.Hindrance

structure Route (P : Type) where
  available : Prop
  protects : Prop
  mandated : Prop
  minutes : P → Nat

variable {P : Type}

def Eligible (r : Route P) : Prop := r.available ∧ r.protects ∧ r.mandated

/-- Pointwise comparison catches work transferred to a previously unpaid helper. -/
def Lighter (a b : Route P) : Prop :=
  (∀ p, a.minutes p ≤ b.minutes p) ∧ ∃ p, a.minutes p < b.minutes p

def Defensible (options : Route P → Prop) (r : Route P) : Prop :=
  options r ∧ Eligible r ∧ ¬ ∃ s, options s ∧ Eligible s ∧ Lighter s r

theorem lighter_trans {a b c : Route P} (ab : Lighter a b) (bc : Lighter b c) :
    Lighter a c := by
  obtain ⟨p, hp⟩ := ab.2
  exact ⟨fun q => Nat.le_trans (ab.1 q) (bc.1 q), p, Nat.lt_of_lt_of_le hp (bc.1 p)⟩

/-- An adverse comparison survives discovering still more alternatives. -/
theorem reopen {small large : Route P → Prop} {r s : Route P}
    (expand : ∀ x, small x → large x) (known : small s)
    (safe : Eligible s) (less : Lighter s r) : ¬ Defensible large r :=
  fun h => h.2.2 ⟨s, expand s known, safe, less⟩

theorem transferred_work {a b : Route P} (p : P) (more : b.minutes p < a.minutes p) :
    ¬ Lighter a b := fun h => Nat.not_lt_of_ge (h.1 p) more

/-- The driver and the reader. Fewer minutes overall can still shift work. -/
def visit (driver reader : Nat) (permit : Prop := True) : Route Bool :=
  ⟨True, True, permit, fun p => if p then driver else reader⟩

example : 12 + 0 < 5 + 60 ∧ ¬ Lighter (visit 12 0) (visit 5 60) :=
  ⟨by decide, transferred_work true (by decide)⟩

theorem capacity_cannot_decide :
    ¬ ∃ f : Prop → Prop, ∀ r : Route Bool, f r.available = r.mandated :=
  no_decoder Route.available Route.mandated (visit 5 60 True) (visit 5 60 False)
    rfl (by simp [visit])

/-- The same dispatch can precede receipt or a missed delivery. -/
structure History where
  dispatch : Nat
  received : Bool

theorem dispatch_cannot_decide :
    ¬ ∃ f : Nat → Bool, ∀ h : History, f h.dispatch = h.received :=
  no_decoder History.dispatch History.received ⟨7, true⟩ ⟨7, false⟩ rfl (by decide)

#print axioms lighter_trans
#print axioms reopen
#print axioms transferred_work
#print axioms capacity_cannot_decide
#print axioms dispatch_cannot_decide
end Eosphorus.Hindrance

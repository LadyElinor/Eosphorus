import Continuity

/-!
Book III. The Anatomy of Power. Opportunities are relative to the documented
information, mandates and means. No duty or intent is inferred from opportunity.
-/
set_option autoImplicit false
namespace Eosphorus.Power
open Eosphorus.Continuity

/-- One route to the same outcome. The lead needs the named act. Other desks
are indispensable inputs to this route. Resources are snapshots as of each tick. -/
structure Route where
  lead : Nat
  otherDesks : List Nat
  informed : Nat
  duration : Nat
  resources : Nat → Resources

def ready (d : Duty) (r : Route) (t : Nat) : Bool :=
  decide (r.informed ≤ t) &&
    viable { d with service := r.duration } r.lead t (r.resources t)

/-- Search through the inclusive bound. A gap in availability is allowed. -/
def earliest (test : Nat → Bool) : Nat → Option Nat
  | 0 => if test 0 then some 0 else none
  | n + 1 =>
    match earliest test n with
    | some t => some t
    | none => if test (n + 1) then some (n + 1) else none

def First (test : Nat → Bool) (bound : Nat) : Option Nat → Prop
  | none => ∀ t, t ≤ bound → test t = false
  | some t => t ≤ bound ∧ test t = true ∧ ∀ s, s < t → test s = false

/-- Both branches are certified, including absence in the searched interval. -/
theorem first_opportunity (test : Nat → Bool) (bound : Nat) :
    First test bound (earliest test bound) := by
  induction bound with
  | zero =>
    cases h : test 0 <;> simp [earliest, First, h]
  | succ n ih =>
    cases h : earliest test n with
    | some t =>
      rw [h] at ih
      obtain ⟨le, ok, before⟩ := ih
      simp only [earliest, h]
      exact ⟨Nat.le.step le, ok, before⟩
    | none =>
      rw [h] at ih
      cases last : test (n + 1) with
      | true =>
        simp only [earliest, h, last, if_true]
        exact ⟨Nat.le_refl _, last, fun s lt => ih s (by omega)⟩
      | false =>
        simp only [earliest, h, last, Bool.false_eq_true, if_false]
        intro t le
        by_cases eq : t = n + 1
        · exact eq.symm ▸ last
        · exact ih t (by omega)

/-- For a specified route, do not use a date before the office was informed. -/
theorem documented_start (d : Duty) (r : Route) (t : Nat)
    (found : earliest (ready d r) d.work.due = some t) :
    r.informed ≤ t ∧ t + r.duration ≤ d.work.due ∧ ∀ s, s < t → ready d r s = false := by
  have result := first_opportunity (ready d r) d.work.due
  rw [found] at result
  obtain ⟨_, good, before⟩ := result
  simp only [ready, viable, timely, Bool.and_eq_true, decide_eq_true_eq] at good
  exact ⟨good.1, good.2.2.2.2.2, before⟩

/-- From the current tick through the original deadline, is there a usable start? -/
def usable (d : Duty) (now : Nat) (r : Route) : Bool :=
  (List.range (d.work.due + 1)).any fun t => decide (now ≤ t) && ready d r t

theorem usable_iff (d : Duty) (now : Nat) (r : Route) :
    usable d now r = true ↔ ∃ t, t ≤ d.work.due ∧ now ≤ t ∧ ready d r t = true := by
  simp [usable, Nat.lt_succ_iff]

def uses (r : Route) (office : Nat) : Bool :=
  decide (r.lead = office ∨ office ∈ r.otherDesks)

def without (routes : List Route) (office : Nat) : List Route :=
  routes.filter fun r => !(uses r office)

def possible (d : Duty) (now : Nat) (routes : List Route) : Bool :=
  routes.any (usable d now)

/-- Test removal, holding the other routes fixed. No initial possibility means
there is no demonstrated dependency on this office. -/
def indispensable (d : Duty) (now : Nat) (routes : List Route) (office : Nat) : Bool :=
  possible d now routes && !(possible d now (without routes office))

/-- The separate premise of control is supplied, never inferred from centrality. -/
def veto (d : Duty) (now : Nat) (routes : List Route)
    (office : Nat) (canWithhold : Bool) : Bool :=
  canWithhold && indispensable d now routes office

theorem alternative_defeats_necessity (d : Duty) (now : Nat) (routes : List Route)
    (office : Nat) (r : Route) (listed : r ∈ routes) (free : uses r office = false)
    (works : usable d now r = true) :
    indispensable d now routes office = false := by
  have survives : possible d now (without routes office) = true := by
    apply List.any_eq_true.mpr
    exact ⟨r, List.mem_filter.mpr ⟨listed, by simp [free]⟩, works⟩
  simp [indispensable, survives]

theorem effective_veto (d : Duty) (now : Nat) (routes : List Route)
    (office : Nat) (canWithhold : Bool) :
    veto d now routes office canWithhold = true ↔
      canWithhold = true ∧ possible d now routes = true ∧
      ∀ r ∈ routes, usable d now r = true → uses r office = true := by
  constructor
  · intro h
    obtain ⟨control, needed⟩ := Bool.and_eq_true.mp h
    refine ⟨control, (Bool.and_eq_true.mp needed).1, ?_⟩
    intro r listed good
    cases dep : uses r office with
    | true => rfl
    | false =>
      have no := alternative_defeats_necessity d now routes office r listed dep good
      rw [no] at needed
      contradiction
  · rintro ⟨control, yes, allUse⟩
    have gone : possible d now (without routes office) = false := by
      cases h : possible d now (without routes office) with
      | false => rfl
      | true =>
        obtain ⟨r, mem, good⟩ := List.any_eq_true.mp h
        obtain ⟨listed, bypass⟩ := List.mem_filter.mp mem
        simp [allUse r listed good] at bypass
    simp [veto, indispensable, control, yes, gone]

end Eosphorus.Power

#print axioms Eosphorus.Power.first_opportunity
#print axioms Eosphorus.Power.documented_start
#print axioms Eosphorus.Power.usable_iff
#print axioms Eosphorus.Power.alternative_defeats_necessity
#print axioms Eosphorus.Power.effective_veto

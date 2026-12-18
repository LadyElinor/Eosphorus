import AuthorityHistory

/- A public reference may change while the matter and its deadline survive.
   This is a conditional model. A reviewer supplies the legal survival finding. -/
set_option autoImplicit false
namespace Eosphorus.StatutoryChange
open Eosphorus.AuthorityHistory

inductive Disposition where
  | preserved | unresolved | discharged
deriving DecidableEq, Repr

structure Matter where
  original : Nat
  citedNow : Nat
  due : Nat
  disposition : Disposition
deriving DecidableEq, Repr

/-- Record a proposed locator. It has no power to settle the matter. -/
def relabel (m : Matter) (next : Nat) : Matter := { m with citedNow := next }

theorem relabel_preserves_record (m : Matter) (next : Nat) :
    (relabel m next).original = m.original ∧ (relabel m next).due = m.due ∧
    (relabel m next).disposition = m.disposition := by
  exact ⟨rfl, rfl, rfl⟩

/-- Review remains open even if survival is uncertain. -/
def needsFollowUp (m : Matter) : Bool := decide (m.disposition ≠ .discharged)

/-- The reference here denotes the exact actor, act and scope of the commission.
    The new statutory locator cannot substitute for that independent reference. -/
def ready (m : Matter) (records : List Grant) (scope tick : Nat) : Bool :=
  decide (m.disposition = .preserved ∧ tick ≤ m.due ∧
    (candidates records scope tick).length = 1)

theorem renumbering_cannot_unlock (m : Matter) (next scope tick : Nat) (gs : List Grant) :
    ready (relabel m next) gs scope tick = ready m gs scope tick := rfl

theorem surviving_duty_without_power (m : Matter) (g : Grant) (scope tick : Nat)
    (survives : m.disposition = .preserved) (revoked : g.revoked = some tick) :
    needsFollowUp m = true ∧ ready m [g] scope tick = false := by
  simp [needsFollowUp, survives, ready, candidates, revoked_at_tick_is_inactive g scope tick revoked]

theorem unresolved_stays_open (m : Matter) (gs : List Grant) (scope tick : Nat)
    (pending : m.disposition = .unresolved) :
    needsFollowUp m = true ∧ ready m gs scope tick = false := by
  simp [needsFollowUp, ready, pending]

theorem overlap_blocks_action (m : Matter) (a b : Grant) (scope tick : Nat)
    (ha : activeAt a scope tick = true) (hb : activeAt b scope tick = true) :
    ready m [a,b] scope tick = false := by
  simp [ready, candidates, ha, hb]

inductive Route where
  | ordinary | requiredClosure | other
deriving DecidableEq, Repr

/-- Restricted to two voting routes. All classification is external. -/
def vote (route : Route) (present yes : Nat) : Option Bool :=
  if present = 0 ∨ yes > present then none else
  match route with
  | .ordinary => some (decide (2 * present ≤ 3 * yes))
  | .requiredClosure => some (decide (present < 2 * yes))
  | .other => none

def closure (route : Route) (present yes : Nat) (quorum notice purpose : Bool) : Bool :=
  quorum && notice && purpose && decide (vote route present yes = some true)

theorem quorum_necessary (r : Route) (p y : Nat) (n a : Bool) :
    closure r p y false n a = false := by simp [closure]

theorem ordinary_implies_majority (p y : Nat) (h : vote .ordinary p y = some true) :
    p < 2 * y := by
  unfold vote at h
  split at h
  · contradiction
  · simp at h
    omega

/-- The same tally can support different answers under different premises. -/
theorem tally_alone_insufficient :
    closure .ordinary 5 3 true true true = false ∧
    closure .requiredClosure 5 3 true true true = true := by decide

end Eosphorus.StatutoryChange
open Eosphorus.StatutoryChange
#print axioms relabel_preserves_record
#print axioms renumbering_cannot_unlock
#print axioms surviving_duty_without_power
#print axioms unresolved_stays_open
#print axioms overlap_blocks_action
#print axioms quorum_necessary
#print axioms ordinary_implies_majority
#print axioms tally_alone_insufficient

namespace Eosphorus.StatutoryChange
open Eosphorus.AuthorityHistory

/-- Direct numbered children supplied from the two December 2026 XML records.
    The caller must establish the correct jurisdiction, version and parent. -/
def covers (children requested : List Nat) : Bool :=
  !requested.isEmpty && requested.all fun n => children.count n == 1

theorem repeal_range_comparison :
    covers (List.range' 1 9) [10,11,12] = false ∧
    covers (List.range' 1 15) [10,11,12] = true := by decide

theorem endpoints_do_not_suffice :
    covers [10,12] [10,12] = true ∧ covers [10,12] [10,11,12] = false := by decide

/-- The only available commission covers a different act. -/
theorem other_act_cannot_supply_grant (m : Matter) (g : Grant) (scope tick : Nat)
    (different : g.ref ≠ scope) : ready m [g] scope tick = false := by
  simp [ready, candidates, activeAt, different]

end Eosphorus.StatutoryChange
#print axioms repeal_range_comparison
#print axioms endpoints_do_not_suffice
#print axioms other_act_cannot_supply_grant

/-!
An authority budget has one supplied issue time and cumulative use.  These
definitions do not authenticate the grant, choose a clock or implement a
durable counter.
-/
import Std

set_option autoImplicit false
namespace Eosphorus.BudgetContinuity

structure Grant where
  id : Nat
  issued : Nat
  ttl : Nat
  maxOperations : Nat
deriving DecidableEq, Repr

def liveAt (grant : Grant) (tick : Nat) : Bool :=
  decide (grant.issued ≤ tick ∧ tick ≤ grant.issued + grant.ttl)

def admits (grant : Grant) (used requested tick : Nat) : Bool :=
  liveAt grant tick && decide (used + requested ≤ grant.maxOperations)

/-- If a grant is freshly stamped at every evaluation, that evaluation can
never demonstrate that the grant has aged past its TTL. -/
theorem refreshed_at_query_is_live (id tick ttl cap : Nat) :
    liveAt ⟨id, tick, ttl, cap⟩ tick = true := by
  simp [liveAt]

/-- A fixed issue time makes the first tick after the inclusive TTL inactive. -/
theorem fixed_issue_expires (grant : Grant) :
    liveAt grant (grant.issued + grant.ttl + 1) = false := by
  simp [liveAt]

/-- Two requests can each pass a per-request check from zero while their
combined use exceeds the advertised cap. -/
theorem local_checks_do_not_bound_cumulative_use (cap : Nat) (positive : 0 < cap) :
    let grant : Grant := ⟨0, 0, 1, cap⟩
    admits grant 0 cap 0 = true ∧
      admits grant 0 cap 0 = true ∧
      grant.maxOperations < cap + cap := by
  simp [admits, liveAt]
  omega

/-- Carrying the first admitted use into the second check enforces the cap. -/
theorem accumulated_use_blocks_second_full_request (cap : Nat) (positive : 0 < cap) :
    let grant : Grant := ⟨0, 0, 1, cap⟩
    admits grant cap cap 0 = false := by
  simp [admits, liveAt]
  omega

end Eosphorus.BudgetContinuity

#print axioms Eosphorus.BudgetContinuity.refreshed_at_query_is_live
#print axioms Eosphorus.BudgetContinuity.fixed_issue_expires
#print axioms Eosphorus.BudgetContinuity.local_checks_do_not_bound_cumulative_use
#print axioms Eosphorus.BudgetContinuity.accumulated_use_blocks_second_full_request

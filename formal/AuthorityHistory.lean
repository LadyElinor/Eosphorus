/-!
Historical authority is evaluated at the query time.  The supplied records
and clock are assumptions: this model neither authenticates a grant nor
confers legitimate power.
-/
set_option autoImplicit false

namespace Eosphorus.AuthorityHistory

structure Grant where
  id : Nat
  ref : Nat
  inserted : Nat
  revoked : Option Nat
  expires : Option Nat
deriving DecidableEq, Repr

def beforeStop (stop : Option Nat) (tick : Nat) : Bool :=
  match stop with
  | none => true
  | some stopTick => decide (tick < stopTick)

def activeAt (grant : Grant) (ref tick : Nat) : Bool :=
  decide (grant.ref = ref ∧ grant.inserted ≤ tick) &&
    beforeStop grant.revoked tick && beforeStop grant.expires tick

def candidates (records : List Grant) (ref tick : Nat) : List Grant :=
  records.filter fun grant => activeAt grant ref tick

theorem future_insertion_is_inactive (grant : Grant) (ref tick : Nat)
    (future : tick < grant.inserted) :
    activeAt grant ref tick = false := by
  simp [activeAt, Nat.not_le_of_lt future]

/-- Adding a future replacement cannot remove an earlier active candidate. -/
theorem future_record_preserves_old_candidate (old future : Grant) (ref tick : Nat)
    (oldActive : activeAt old ref tick = true)
    (futureTime : tick < future.inserted) :
    old ∈ candidates [future, old] ref tick := by
  simp [candidates, oldActive, future_insertion_is_inactive future ref tick futureTime]

/-- A revocation takes effect at its recorded instant. -/
theorem revoked_at_tick_is_inactive (grant : Grant) (ref tick : Nat)
    (revoked : grant.revoked = some tick) :
    activeAt grant ref tick = false := by
  simp [activeAt, beforeStop, revoked]

end Eosphorus.AuthorityHistory

#print axioms Eosphorus.AuthorityHistory.future_insertion_is_inactive
#print axioms Eosphorus.AuthorityHistory.future_record_preserves_old_candidate
#print axioms Eosphorus.AuthorityHistory.revoked_at_tick_is_inactive

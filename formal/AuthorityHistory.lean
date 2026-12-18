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
  | some at => decide (tick < at)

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

/-- If exactly one supplied record is active, the historical candidate list
contains that record even when later records are retained in the archive. -/
theorem unique_historical_candidate (records : List Grant) (grant : Grant)
    (ref tick : Nat)
    (present : grant ∈ records)
    (active : activeAt grant ref tick = true)
    (unique : ∀ other ∈ records, activeAt other ref tick = true → other = grant) :
    candidates records ref tick = [grant] := by
  apply List.ext
  intro other
  simp only [candidates, List.mem_filter, List.mem_singleton]
  constructor
  · rintro ⟨inRecords, otherActive⟩
    exact unique other inRecords otherActive
  · intro same
    subst other
    exact ⟨present, active⟩

end Eosphorus.AuthorityHistory

#print axioms Eosphorus.AuthorityHistory.future_insertion_is_inactive
#print axioms Eosphorus.AuthorityHistory.future_record_preserves_old_candidate
#print axioms Eosphorus.AuthorityHistory.revoked_at_tick_is_inactive
#print axioms Eosphorus.AuthorityHistory.unique_historical_candidate

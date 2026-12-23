import Std

set_option autoImplicit false
namespace Eosphorus.ServiceReform

/-- One declared cohort, service and time window. These findings do not
authenticate the counts or establish an individual's legal eligibility. -/
structure Cell where
  key : Nat
  floor : Nat
  delivered : Nat
  denialsChecked : Option Bool
  overpaymentsChecked : Option Bool
  humanReview : Option Bool

def cellPass (c : Cell) : Bool :=
  decide (c.floor ≤ c.delivered ∧ c.denialsChecked = some true ∧
    c.overpaymentsChecked = some true ∧ c.humanReview = some true)

structure Duty where
  key : Nat
  resolved : Option Bool
  conflict : Option Bool
deriving DecidableEq

def dutyPass (d : Duty) : Bool :=
  decide (d.resolved = some true ∧ d.conflict = some false)

structure Review where
  provider : Nat
  publicOwner : Nat
  revision : Nat
  reviewedRevision : Nat
  requiredCells : List Nat
  cells : List Cell
  requiredDuties : List Nat
  duties : List Duty
  rosterVerified : Option Bool
  dutyRosterVerified : Option Bool
  publicResponsibility : Option Bool
  fallbackVerified : Option Bool
  burdenAudited : Option Bool
  comparatorReviewed : Option Bool
  dissentReviewed : Option Bool

def cellReview (r : Review) : Bool :=
  decide (r.requiredCells ≠ [] ∧ r.requiredCells.Nodup ∧
    r.rosterVerified = some true ∧ r.cells.map Cell.key = r.requiredCells) &&
  r.cells.all cellPass

def dutyReview (r : Review) : Bool :=
  decide (r.requiredDuties.Nodup ∧ r.dutyRosterVerified = some true ∧
    r.duties.map Duty.key = r.requiredDuties) && r.duties.all dutyPass

def serviceReview (r : Review) : Bool :=
  cellReview r && decide (r.revision = r.reviewedRevision ∧
    r.publicResponsibility = some true ∧ r.fallbackVerified = some true ∧
    r.burdenAudited = some true ∧ r.comparatorReviewed = some true ∧
    r.dissentReviewed = some true)

def closureReview (r : Review) : Bool := serviceReview r && dutyReview r

def replaceProvider (r : Review) (provider : Nat) : Review :=
  { r with provider := provider, revision := r.revision + 1 }

theorem replacement_preserves_owner_and_duties (r : Review) (p : Nat) :
    (replaceProvider r p).publicOwner = r.publicOwner ∧
    (replaceProvider r p).requiredDuties = r.requiredDuties ∧
    (replaceProvider r p).duties = r.duties := ⟨rfl, rfl, rfl⟩

theorem replacement_preserves_duty_review (r : Review) (p : Nat) :
    dutyReview (replaceProvider r p) = dutyReview r := rfl

theorem current_review_expires_on_replacement (r : Review) (p : Nat)
    (h : r.revision = r.reviewedRevision) :
    serviceReview (replaceProvider r p) = false := by
  have different : r.revision + 1 ≠ r.reviewedRevision := by omega
  simp [serviceReview, replaceProvider, different]

theorem closure_requires_both (r : Review) (h : closureReview r = true) :
    serviceReview r = true ∧ dutyReview r = true := by
  simpa only [closureReview, Bool.and_eq_true] using h

theorem no_empty_service_roster (r : Review) (h : r.requiredCells = []) :
    cellReview r = false := by simp [cellReview, h]

theorem unknown_duty_roster_blocks (r : Review) (h : r.dutyRosterVerified = none) :
    dutyReview r = false := by simp [dutyReview, h]

theorem missing_denial_check (c : Cell) (h : c.denialsChecked = none) :
    cellPass c = false := by simp [cellPass, h]

theorem missing_payment_check (c : Cell) (h : c.overpaymentsChecked = none) :
    cellPass c = false := by simp [cellPass, h]

theorem missing_human_review (c : Cell) (h : c.humanReview = none) :
    cellPass c = false := by simp [cellPass, h]

theorem conflict_blocks_resolution (d : Duty) (h : d.conflict = some true) :
    dutyPass d = false := by simp [dutyPass, h]

/-- Signed net principal, not an assertion that cash was received. -/
def netPrincipal (gross credits offsets : Nat) : Int :=
  (gross : Int) - (credits : Int) - (offsets : Int)

def report (gross credits offsets : Nat) (cash : Option Nat) : Int × Option Nat :=
  (netPrincipal gross credits offsets, cash)

theorem gross_does_not_determine_net :
    netPrincipal 128 0 0 ≠ netPrincipal 128 49 1 := by decide

theorem principal_does_not_determine_cash :
    (report 128 49 1 none).1 = (report 128 49 1 (some 90)).1 ∧
    (report 128 49 1 none).2 ≠ (report 128 49 1 (some 90)).2 := by decide

/-- Costs in a common basis; supplied monetary categories are disjoint.
    Harms which are not priced remain in the separate service/duty ledger. -/
def netSaving (base admin transition shifted : Nat) (complete : Option Bool) : Option Int :=
  if complete = some true then
    some ((base : Int) - (admin : Int) - (transition : Int) - (shifted : Int))
  else none

theorem unknown_comparison_withholds_saving (b a t s : Nat) :
    netSaving b a t s none = none := rfl

theorem burden_reverses_saving :
    netSaving 100 80 5 0 (some true) = some 15 ∧
    netSaving 100 80 5 30 (some true) = some (-15) := by decide

#print axioms replacement_preserves_owner_and_duties
#print axioms replacement_preserves_duty_review
#print axioms current_review_expires_on_replacement
#print axioms closure_requires_both
#print axioms no_empty_service_roster
#print axioms unknown_duty_roster_blocks
#print axioms missing_denial_check
#print axioms missing_payment_check
#print axioms missing_human_review
#print axioms conflict_blocks_resolution
#print axioms gross_does_not_determine_net
#print axioms principal_does_not_determine_cash
#print axioms unknown_comparison_withholds_saving
#print axioms burden_reverses_saving
end Eosphorus.ServiceReform

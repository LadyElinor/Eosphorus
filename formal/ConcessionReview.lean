import Std

set_option autoImplicit false
namespace Eosphorus.ConcessionReview

inductive Grade where
  | failed | partialCredit | strong | unknown
  deriving DecidableEq, Repr

def points : Grade → Nat
  | .failed | .unknown => 0
  | .partialCredit => 1
  | .strong => 2

theorem points_bound (g : Grade) : points g ≤ 2 := by
  cases g <;> decide

/-- Exactly the eight supplied dimensions. Unknown is not a failing finding. -/
structure Rubric where
  baseline : Grade
  valuation : Grade
  risk : Grade
  flexibility : Grade
  generations : Grade
  incidence : Grade
  governance : Grade
  exit : Grade

def grades (r : Rubric) : List Grade :=
  [r.baseline, r.valuation, r.risk, r.flexibility, r.generations,
    r.incidence, r.governance, r.exit]

def lower (r : Rubric) : Nat :=
  points r.baseline + points r.valuation + points r.risk + points r.flexibility +
    points r.generations + points r.incidence + points r.governance + points r.exit

def score (r : Rubric) : Option Nat :=
  if (grades r).all (fun g => g != .unknown) then some (lower r) else none

theorem lower_bound (r : Rubric) : lower r ≤ 16 := by
  have a := points_bound r.baseline
  have b := points_bound r.valuation
  have c := points_bound r.risk
  have d := points_bound r.flexibility
  have e := points_bound r.generations
  have f := points_bound r.incidence
  have g := points_bound r.governance
  have h := points_bound r.exit
  unfold lower
  omega

theorem scored_bound (r : Rubric) (n : Nat) (h : score r = some n) : n ≤ 16 := by
  unfold score at h
  split at h
  · have eq : lower r = n := Option.some.inj h
    rw [← eq]
    exact lower_bound r
  · contradiction

inductive Band where
  | reject | renegotiate | guardrails
  deriving DecidableEq, Repr

def band (r : Rubric) : Option Band :=
  (score r).map fun n => if n ≤ 8 then .reject else if n ≤ 12 then .renegotiate else .guardrails

/-- Supplied, independently reviewed comparisons in common signed NPV units.
No discount rate or scenario probability is inferred here. -/
def advantage (concession publicValue : Int) : Int := concession - publicValue

theorem stronger_baseline_weakens (c p q : Int) (h : p ≤ q) :
    advantage c q ≤ advantage c p := by
  unfold advantage
  omega

theorem weak_baseline_reversal :
    0 < advantage 100 90 ∧ advantage 100 110 < 0 := by decide

/-- Same buyer loss, opposite comparative public result. -/
structure Outcome where
  buyerLoss : Nat
  concessionValue : Int
  publicValue : Int

theorem buyer_loss_not_public_advantage :
    ∃ a b : Outcome, a.buyerLoss = b.buyerLoss ∧
      0 < advantage a.concessionValue a.publicValue ∧
      advantage b.concessionValue b.publicValue < 0 := by
  exact ⟨⟨20, 100, 90⟩, ⟨20, 100, 110⟩, rfl, by decide, by decide⟩

/-- A positive finding is supplied, not inferred from the numerical rubric.
Revision denotes the exact current contract and comparison dossier. -/
structure Review where
  rubric : Rubric
  independentBaseline : Option Bool
  comparableValuation : Option Bool
  sensitivity : Option Bool
  adaptability : Option Bool
  safeguards : Option Bool
  authority : Option Bool
  riskAdjustedDelta : Option Int
  revision : Nat
  auditedRevision : Option Nat

def positiveDelta (d : Option Int) : Bool :=
  match d with
  | none => false
  | some v => decide (0 < v)

def proceed (r : Review) : Bool :=
  (band r.rubric == some .guardrails) &&
  (grades r.rubric).all (fun g => g != .failed) &&
  (r.rubric.baseline == .strong) && (r.rubric.valuation == .strong) &&
  (r.independentBaseline == some true) &&
  (r.comparableValuation == some true) && (r.sensitivity == some true) &&
  (r.adaptability == some true) && (r.safeguards == some true) &&
  (r.authority == some true) && positiveDelta r.riskAdjustedDelta &&
  (r.auditedRevision == some r.revision)

theorem proceed_requires_band (r : Review) (h : proceed r = true) :
    band r.rubric = some .guardrails := by
  simp only [proceed, Bool.and_eq_true, and_assoc] at h
  simpa using h.1

theorem missing_baseline_blocks (r : Review) (h : r.independentBaseline = none) :
    proceed r = false := by simp [proceed, h]

theorem nonpositive_advantage_blocks (r : Review) (v : Int)
    (eq : r.riskAdjustedDelta = some v) (h : v ≤ 0) :
    proceed r = false := by
  have no : ¬ 0 < v := by omega
  simp [proceed, eq, positiveDelta, no]

theorem missing_advantage_blocks (r : Review) (h : r.riskAdjustedDelta = none) :
    proceed r = false := by simp [proceed, h, positiveDelta]

theorem stale_amendment_blocks (r : Review) (v : Nat)
    (eq : r.auditedRevision = some v) (h : v < r.revision) :
    proceed r = false := by
  have ne : v ≠ r.revision := by omega
  simp [proceed, eq, ne]

/-- Commitments and cash receipts have different accounting roles. -/
def cashReceived (initial receivedAmendments : Nat) : Nat := initial + receivedAmendments

def committedCash (initial receivedAmendments outstanding : Nat) : Nat :=
  cashReceived initial receivedAmendments + outstanding

theorem unpaid_commitment_not_receipt (i a o : Nat) (h : 0 < o) :
    cashReceived i a < committedCash i a o := by
  unfold committedCash
  omega

/-- Nominal comparison only: costs not identified by gross collections. -/
def operatorNet (gross costs : Nat) : Int := (gross : Int) - (costs : Int)

structure CashWorld where
  stateCash : Nat
  grossTolls : Nat
  operatorCosts : Nat

def cashSummary (w : CashWorld) : Nat × Nat := (w.stateCash, w.grossTolls)

theorem same_cash_gross_different_net :
    ∃ a b : CashWorld, cashSummary a = cashSummary b ∧
      operatorNet a.grossTolls a.operatorCosts ≠ operatorNet b.grossTolls b.operatorCosts := by
  exact ⟨⟨20, 100, 30⟩, ⟨20, 100, 90⟩, rfl, by decide⟩

/-- Exact scaled tariff factors, in basis points. Not a demand model. -/
def twoFloors (a b : Nat) : Nat := (10000 + a) * (10000 + b)
def oneFloor (a : Nat) : Nat := (10000 + a) * 10000

theorem semiannual_floor_exceeds_old_annual :
    oneFloor 200 < twoFloors 150 150 := by decide

theorem higher_tariff_can_have_lower_gross :
    100 < 120 ∧ 120 * 50 < 100 * 100 := by decide

/-- Contributions belong to one completed project and a common cost scope.
Missing contributions are not zero. -/
inductive Funding where
  | unresolved | leaseOnly | federalFormulaOnly | cofunded | otherNonlease
  deriving DecidableEq, Repr

def funding (lease federalFormula other : Option Nat) : Funding :=
  match lease, federalFormula, other with
  | some l, some f, some o =>
    if l + f + o = 0 then .unresolved
    else if l > 0 then
      if f + o > 0 then .cofunded else .leaseOnly
    else if o = 0 then .federalFormulaOnly else .otherNonlease
  | _, _, _ => .unresolved

theorem unknown_funding_never_exclusive (f o : Option Nat) :
    funding none f o = .unresolved := by
  cases f <;> cases o <;> rfl

theorem cofunding_not_exclusive (l f o : Nat) (hl : 0 < l) (hn : 0 < f + o) :
    funding (some l) (some f) (some o) = .cofunded := by
  have nz : l + f + o ≠ 0 := by omega
  simp [funding, nz, hl, hn]

theorem equal_cost_different_attribution :
    funding (some 100) (some 0) (some 0) = .leaseOnly ∧
    funding (some 50) (some 50) (some 0) = .cofunded ∧
    100 + 0 + 0 = 50 + 50 + 0 := by decide

#print axioms points_bound
#print axioms lower_bound
#print axioms scored_bound
#print axioms stronger_baseline_weakens
#print axioms weak_baseline_reversal
#print axioms buyer_loss_not_public_advantage
#print axioms proceed_requires_band
#print axioms missing_baseline_blocks
#print axioms nonpositive_advantage_blocks
#print axioms missing_advantage_blocks
#print axioms stale_amendment_blocks
#print axioms unpaid_commitment_not_receipt
#print axioms same_cash_gross_different_net
#print axioms semiannual_floor_exceeds_old_annual
#print axioms higher_tariff_can_have_lower_gross
#print axioms unknown_funding_never_exclusive
#print axioms cofunding_not_exclusive
#print axioms equal_cost_different_attribution

end Eosphorus.ConcessionReview

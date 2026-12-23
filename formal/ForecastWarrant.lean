import Std

set_option autoImplicit false
namespace Eosphorus.ForecastWarrant

inductive Kind where
  | appropriation | lifecycle
deriving DecidableEq

/-- Accounting basis names supplied currency, price convention and components.
    Equality of these identifiers is not authentication. -/
structure Scope where
  subject : Nat
  revision : Nat
  kind : Kind
  horizon : Nat
  accountingBasis : Nat
deriving DecidableEq

def supportsScope (estimated claimed : Scope) : Bool := decide (estimated = claimed)

theorem supported_scope_matches (e c : Scope) (h : supportsScope e c = true) : e = c := by
  simpa only [supportsScope, decide_eq_true_eq] using h

theorem appropriation_not_lifecycle (e c : Scope)
    (he : e.kind = .appropriation) (hc : c.kind = .lifecycle) :
    supportsScope e c = false := by
  have different : e ≠ c := by
    intro eq
    have kindEq : e.kind = c.kind := congrArg Scope.kind eq
    rw [he, hc] at kindEq
    cases kindEq
  simp [supportsScope, different]

structure Scenario where
  key : Nat
  adverse : Bool
  cost : Nat
  independentlyExamined : Option Bool

structure Review where
  scope : Scope
  reviewedScope : Scope
  now : Nat
  availableAt : Nat
  validThrough : Nat
  limit : Nat
  requiredScenarios : List Nat
  scenarios : List Scenario
  assumptionsChallenged : Option Bool
  rosterVerified : Option Bool
  lifecycleComplete : Option Bool
  dissentPreserved : Option Bool
  objectionsResolved : Option Bool
  exposureAuthority : Option Bool

def scopeCurrent (r : Review) : Bool :=
  decide (r.reviewedScope = r.scope ∧ r.scope.kind = .lifecycle ∧
    r.availableAt ≤ r.now ∧ r.now ≤ r.validThrough)

def scenarioReview (r : Review) : Bool :=
  decide (r.requiredScenarios.Nodup ∧ r.rosterVerified = some true ∧
    r.scenarios.map Scenario.key = r.requiredScenarios) &&
  r.scenarios.any Scenario.adverse && r.scenarios.any (fun s => !s.adverse) &&
  r.scenarios.all (fun s => decide (s.independentlyExamined = some true))

def withinLimit (r : Review) : Bool :=
  scenarioReview r && r.scenarios.all (fun s => decide (s.cost ≤ r.limit))

def commitmentReview (r : Review) : Bool :=
  scopeCurrent r && withinLimit r &&
  decide (r.assumptionsChallenged = some true ∧ r.lifecycleComplete = some true ∧
    r.dissentPreserved = some true ∧ r.objectionsResolved = some true ∧
    r.exposureAuthority = some true)

theorem commitment_requires_current_scope_and_limit (r : Review)
    (h : commitmentReview r = true) :
    scopeCurrent r = true ∧ withinLimit r = true := by
  simp only [commitmentReview, Bool.and_eq_true, and_assoc] at h
  exact ⟨h.1, h.2.1⟩

theorem stale_scope_blocks (r : Review) (h : r.reviewedScope ≠ r.scope) :
    scopeCurrent r = false := by simp [scopeCurrent, h]

theorem late_evidence_blocks (r : Review) (h : r.now < r.availableAt) :
    scopeCurrent r = false := by
  have hn : ¬ r.availableAt ≤ r.now := by omega
  simp [scopeCurrent, hn]

theorem expired_evidence_blocks (r : Review) (h : r.validThrough < r.now) :
    scopeCurrent r = false := by
  have hn : ¬ r.now ≤ r.validThrough := by omega
  simp [scopeCurrent, hn]

theorem unknown_challenge_blocks (r : Review) (h : r.assumptionsChallenged = none) :
    commitmentReview r = false := by simp [commitmentReview, h]

theorem unresolved_objection_blocks (r : Review) (h : r.objectionsResolved = some false) :
    commitmentReview r = false := by simp [commitmentReview, h]

theorem missing_roster_blocks (r : Review) (h : r.rosterVerified = none) :
    scenarioReview r = false := by simp [scenarioReview, h]

theorem no_adverse_blocks (r : Review) (h : r.scenarios.any Scenario.adverse = false) :
    scenarioReview r = false := by simp [scenarioReview, h]

theorem no_scenarios_blocks (r : Review) (h : r.scenarios = []) :
    scenarioReview r = false := by simp [scenarioReview, h]

#print axioms supported_scope_matches
#print axioms appropriation_not_lifecycle
#print axioms commitment_requires_current_scope_and_limit
#print axioms stale_scope_blocks
#print axioms late_evidence_blocks
#print axioms expired_evidence_blocks
#print axioms unknown_challenge_blocks
#print axioms unresolved_objection_blocks
#print axioms missing_roster_blocks
#print axioms no_adverse_blocks
#print axioms no_scenarios_blocks
end Eosphorus.ForecastWarrant

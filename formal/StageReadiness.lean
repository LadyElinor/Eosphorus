import Std

set_option autoImplicit false
namespace Eosphorus.StageReadiness

/-- A stipulated current assessment, not source authentication. -/
structure Front where
  land : Option Bool
  utilities : Option Bool
  agreements : Option Bool
  rosterComplete : Bool

/-- A known blocker is distinct from an unresolved assessment. A positive
    result requires all three checks and an independently supplied roster. -/
def readiness (f : Front) : Option Bool :=
  if f.land = some false ∨ f.utilities = some false ∨ f.agreements = some false
  then some false
  else if f.rosterComplete = true ∧ f.land = some true ∧
      f.utilities = some true ∧ f.agreements = some true
    then some true else none

theorem positive_requires_all (f : Front) (h : readiness f = some true) :
    f.rosterComplete = true ∧ f.land = some true ∧
      f.utilities = some true ∧ f.agreements = some true := by
  unfold readiness at h
  split at h
  · contradiction
  · split at h
    · assumption
    · contradiction

theorem known_land_blocker (f : Front) (h : f.land = some false) :
    readiness f = some false := by simp [readiness, h]

theorem incomplete_roster_not_ready (f : Front) (h : f.rosterComplete = false) :
    readiness f ≠ some true := by
  intro yes
  have complete := (positive_requires_all f yes).1
  simp [h] at complete

structure Project where
  first : Front
  second : Front
  projectedFirstReady : Bool
  fundingDeadline : Nat

def landCount (p : Project) : Nat :=
  (if p.first.land = some true then 1 else 0) +
  (if p.second.land = some true then 1 else 0)

def headline (p : Project) : Nat × Bool × Nat :=
  (landCount p, p.projectedFirstReady, p.fundingDeadline)

def readyFront : Front := ⟨some true, some true, some true, true⟩
def blockedFront : Front := ⟨some false, some true, some true, true⟩
def firstReady : Project := ⟨readyFront, blockedFront, true, 10⟩
def firstBlocked : Project := ⟨blockedFront, readyFront, true, 10⟩

theorem equal_aggregate_opposite_current_stage :
    headline firstReady = headline firstBlocked ∧
      readiness firstReady.first = some true ∧
      readiness firstBlocked.first = some false := by decide

theorem no_aggregate_only_gate (f : Nat × Bool × Nat → Option Bool)
    (correct : ∀ p, f (headline p) = readiness p.first) : False := by
  have h₁ : f (1, true, 10) = some true := correct firstReady
  have h₂ : f (1, true, 10) = some false := correct firstBlocked
  have impossible : (some true : Option Bool) = some false := h₁.symm.trans h₂
  cases impossible

/-- Other workfronts are irrelevant *only* if the roster for this phase
    really includes every applicable dependency. -/
theorem bounded_phase_not_global_completion :
    readiness firstReady.first = some true ∧
      readiness firstReady.second = some false := by decide

/-- Supplied identifiers and interval in which the evidence is warranted.
    Availability is when the evidence can actually enter the decision. -/
structure Receipt where
  front : Nat
  revision : Nat
  kind : Nat
  availableAt : Nat
  validThrough : Nat
  finding : Option Bool

def query (front revision kind cutoff : Nat) (r : Receipt) : Option Bool :=
  if r.front = front ∧ r.revision = revision ∧ r.kind = kind ∧
      r.availableAt ≤ cutoff ∧ cutoff ≤ r.validThrough
  then r.finding else none

theorem late_receipt_unknown (front revision kind cutoff : Nat) (r : Receipt)
    (h : cutoff < r.availableAt) :
    query front revision kind cutoff r = none := by
  have hn : ¬ r.availableAt ≤ cutoff := by omega
  simp [query, hn]

theorem wrong_revision_unknown (front revision kind cutoff : Nat) (r : Receipt)
    (h : r.revision ≠ revision) :
    query front revision kind cutoff r = none := by simp [query, h]

theorem expired_receipt_unknown (front revision kind cutoff : Nat) (r : Receipt)
    (h : r.validThrough < cutoff) :
    query front revision kind cutoff r = none := by
  have hn : ¬ cutoff ≤ r.validThrough := by omega
  simp [query, hn]

theorem wrong_kind_unknown (front revision kind cutoff : Nat) (r : Receipt)
    (h : r.kind ≠ kind) :
    query front revision kind cutoff r = none := by simp [query, h]

theorem missing_not_blocker : readiness ⟨none, some true, some true, true⟩ = none := by decide

#print axioms positive_requires_all
#print axioms known_land_blocker
#print axioms incomplete_roster_not_ready
#print axioms equal_aggregate_opposite_current_stage
#print axioms no_aggregate_only_gate
#print axioms bounded_phase_not_global_completion
#print axioms late_receipt_unknown
#print axioms wrong_revision_unknown
#print axioms expired_receipt_unknown
#print axioms wrong_kind_unknown
#print axioms missing_not_blocker
end Eosphorus.StageReadiness

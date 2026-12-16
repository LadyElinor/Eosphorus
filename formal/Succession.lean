import Continuity

set_option autoImplicit false
namespace Eosphorus.Succession
open Eosphorus.Office Eosphorus.Continuity

structure Register where
  duty : Duty
  reviewAt : Nat
  deriving DecidableEq

def step (s : Register) (entry : Offer × Nat) : Register :=
  {s with duty := transfer s.duty entry.1 entry.2}

def replay (s : Register) (log : List (Offer × Nat)) : Register :=
  log.foldl step s

theorem resume (s : Register) (before after : List (Offer × Nat)) :
    replay (replay s before) after = replay s (before ++ after) := by
  simp [replay, List.foldl_append]

def commitments (s : Register) :=
  (s.reviewAt, s.duty.work.due, s.duty.work.objections, s.duty.work.losses,
    s.duty.callsStopped, s.duty.needs)

theorem carry (s : Register) (log : List (Offer × Nat)) :
    commitments (replay s log) = commitments s := by
  induction log generalizing s with
  | nil => rfl
  | cons e es ih =>
    change commitments (replay (step s e) es) = _
    rw [ih]
    unfold step transfer
    split <;> rfl

structure Observation where
  act : Act
  tenure : Nat
  record : Nat
  seen : Nat
  deriving DecidableEq

structure Approval where
  basis : Observation
  issued : Nat
  expiresBefore : Nat

/-- A single proposed service, with a separately supplied live mandate.
This tests evidence for starting now. It never records completion. -/
def serviceEvidence (s : Register) (now : Nat) (resources : Resources)
    (obs : Observation) (a : Approval) : Bool :=
  decide (obs.act = task s.duty s.duty.work.owner ∧ obs.tenure = s.duty.serial ∧
    s.duty.since ≤ obs.seen ∧ obs.seen ≤ a.issued ∧ a.issued ≤ now ∧
    now < a.expiresBefore ∧ a.basis = obs) &&
  viable s.duty s.duty.work.owner now resources

theorem exact_tenure (s : Register) (now : Nat) (r : Resources)
    (o : Observation) (a : Approval) (ok : serviceEvidence s now r o a = true) :
    a.basis = o ∧ a.basis.tenure = s.duty.serial ∧ s.duty.since ≤ o.seen := by
  simp only [serviceEvidence, Bool.and_eq_true, decide_eq_true_eq] at ok
  obtain ⟨_, generation, fresh, _, _, _, same⟩ := ok.1
  exact ⟨same, (congrArg Observation.tenure same).trans generation, fresh⟩

theorem retirement (s : Register) (o : Offer) (t now : Nat) (r : Resources)
    (obs : Observation) (a : Approval) (old : a.basis.tenure = s.duty.serial)
    (ok : qualifies s.duty o t = true) :
    serviceEvidence (step s (o,t)) now r obs a ≠ true := by
  intro acceptedNow
  have h := (exact_tenure _ _ _ _ _ acceptedNow).2.1
  simp [step, transfer, ok, old] at h

/-- Prior authority to find an alternative, separate from a service grant.
Absence is a verified event for the specific holder and tenure. -/
structure Cover where
  office : Nat
  forAct : Act
  tenure : Nat
  designated : Nat
  expiresBefore : Nat
  accepted : Nat

inductive Route where
  | ordinary (owner : Nat)
  | coordinate (office : Nat)
  | uncovered
  deriving DecidableEq

def route (s : Register) (now : Nat) (absent : Option Observation) (cover : Option Cover) : Route :=
  let act := task s.duty s.duty.work.owner
  if absent.any (fun o => decide (o.act = act ∧ o.tenure = s.duty.serial ∧
      s.duty.since ≤ o.seen ∧ o.seen ≤ now)) then
    match cover with
    | none => .uncovered
    | some c =>
      if c.office ≠ s.duty.work.owner ∧ c.forAct = act ∧ c.tenure = s.duty.serial ∧
        c.designated ≤ c.accepted ∧ absent.any (fun o => decide (c.designated ≤ o.seen)) = true ∧ c.accepted ≤ now ∧ now < c.expiresBefore
      then .coordinate c.office else .uncovered
  else .ordinary s.duty.work.owner

/-- A current absence blocks reliance on otherwise good service papers.
A coordinator can seek another offer, never dispatch under the absent owner's approval. -/
def readyNow (s : Register) (now : Nat) (resources : Resources)
    (obs : Observation) (a : Approval) (absence : Option Observation) (cover : Option Cover) : Bool :=
  decide (route s now absence cover = .ordinary s.duty.work.owner) &&
    serviceEvidence s now resources obs a

theorem coordination_is_not_dispatch (s : Register) (now : Nat) (r : Resources)
    (o : Observation) (a : Approval) (absence : Option Observation) (cover : Option Cover)
    (office : Nat) (assigned : route s now absence cover = .coordinate office) :
    readyNow s now r o a absence cover = false := by simp [readyNow, assigned]

theorem disappearance_without_cover (s : Register) (now id : Nat) (current : s.duty.since ≤ now) :
    route s now (some ⟨task s.duty s.duty.work.owner,s.duty.serial,id,now⟩) none =
      .uncovered := by simp [route, current]

end Eosphorus.Succession
#print axioms Eosphorus.Succession.resume
#print axioms Eosphorus.Succession.carry
#print axioms Eosphorus.Succession.exact_tenure
#print axioms Eosphorus.Succession.retirement
#print axioms Eosphorus.Succession.disappearance_without_cover
#print axioms Eosphorus.Succession.coordination_is_not_dispatch

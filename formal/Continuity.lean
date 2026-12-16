import Eosphorus

/-!
Book II. Who owes the ride? We study an open task. The office answerable
for follow-up may lack power to perform it. Evidence is supplied by the caller.
All times use one clock. Finish by the deadline, strictly before revocation.
-/
set_option autoImplicit false

namespace Eosphorus.Continuity
open Eosphorus.Office

/-- Matter and revision identify one specific promise, including its terms.
The serial distinguishes a return to a previous owner from its earlier tenure. -/
structure Duty where
  work : Work
  matter : Nat
  revision : Nat
  serial : Nat
  since : Nat
  service : Nat
  backup : Nat
  needs : List Nat
  callsStopped : Bool
  deriving DecidableEq

def task (d : Duty) (officer : Nat) : Act :=
  ⟨officer, d.matter, d.revision⟩

/-- An affirmative acceptance names the exact act and the tenure it came from. -/
structure Acceptance where
  act : Act
  sender : Nat
  serial : Nat
  recorded : Nat

structure Grant where
  mandate : Mandate
  recorded : Nat

/-- A continuous commitment of resources from confirmation through last.
A later loss can invalidate readiness without undoing a valid handoff. -/
structure Staffing where
  act : Act
  confirmed : Nat
  last : Nat
  lostAt : Option Nat

/-- Access required at dispatch, for example a depot key. Separate from
the commitment of staff through completion. Each line names its own act. -/
structure Access where
  act : Act
  key : Nat
  recorded : Nat
  first : Nat
  last : Nat

structure Resources where
  grant : Option Grant
  staff : Option Staffing
  access : List Access

structure Offer where
  successor : Nat
  assent : Option Acceptance
  resources : Resources

def intact (stop : Option Nat) (tick : Nat) : Bool :=
  match stop with
  | none => true
  | some t => decide (tick < t)

def live (m : Mandate) (a : Act) (tick : Nat) : Bool :=
  decide (m.act = a ∧ m.start ≤ tick ∧ tick ≤ m.last) && intact m.revokedAt tick

theorem live_iff (m : Mandate) (a : Act) (tick : Nat) :
    live m a tick = true ↔ InForce m a tick := by
  rcases m with ⟨act, first, last, _ | t⟩ <;> simp [live, intact, InForce, and_assoc]

def accepted (d : Duty) (o : Offer) (now : Nat) : Bool :=
  match o.assent with
  | none => false
  | some a => decide (o.successor ≠ d.work.owner ∧ a.act = task d o.successor ∧
      a.sender = d.work.owner ∧ a.serial = d.serial ∧
      d.since ≤ a.recorded ∧ a.recorded ≤ now)

def authorized (d : Duty) (who now : Nat) (r : Resources) : Bool :=
  match r.grant with
  | none => false
  | some g => decide (g.recorded ≤ now) &&
      live g.mandate (task d who) now &&
      live g.mandate (task d who) (now + d.service)

def staffed (d : Duty) (who now : Nat) (r : Resources) : Bool :=
  match r.staff with
  | none => false
  | some s => decide (s.act = task d who ∧ s.confirmed ≤ now ∧
      now + d.service ≤ s.last) && intact s.lostAt (now + d.service)

/-- All listed prerequisites have to meet at the same dispatch time. -/
def capacity (d : Duty) (who now : Nat) (r : Resources) : Bool :=
  staffed d who now r && d.needs.all fun k =>
    r.access.any fun w => decide (w.act = task d who ∧ w.key = k ∧
      w.recorded ≤ now ∧ w.first ≤ now ∧ now ≤ w.last)

def timely (d : Duty) (now : Nat) : Bool :=
  decide (d.since ≤ now ∧ 0 < d.service ∧ 0 < d.backup ∧ now + d.service ≤ d.work.due)

/-- Starting now, with the entire service still to do. -/
def viable (d : Duty) (who now : Nat) (r : Resources) : Bool :=
  authorized d who now r && capacity d who now r && timely d now

def qualifies (d : Duty) (o : Offer) (now : Nat) : Bool :=
  accepted d o now && viable d o.successor now o.resources

/-- Only the owner and the markers of its tenure change. No grant is issued. -/
def transfer (d : Duty) (o : Offer) (now : Nat) : Duty :=
  if qualifies d o now then
    { d with work := Office.pass d.work o.successor true,
             serial := d.serial + 1, since := now }
  else d

theorem four_conditions (d : Duty) (o : Offer) (now : Nat) :
    qualifies d o now = true ↔
      accepted d o now = true ∧ authorized d o.successor now o.resources = true ∧
      capacity d o.successor now o.resources = true ∧ timely d now = true := by
  simp [qualifies, viable, and_assoc]

theorem sender_retains (d : Duty) (o : Offer) (now : Nat)
    (missing : ¬ (accepted d o now = true ∧
      authorized d o.successor now o.resources = true ∧
      capacity d o.successor now o.resources = true ∧ timely d now = true)) :
    transfer d o now = d := by
  have rejected := mt (four_conditions d o now).mp missing
  simp [transfer, rejected]

theorem accepted_scope (d : Duty) (o : Offer) (now : Nat)
    (ok : accepted d o now = true) :
    o.successor ≠ d.work.owner ∧ ∃ a, o.assent = some a ∧
      a.act = task d o.successor ∧ a.sender = d.work.owner ∧ a.serial = d.serial ∧
      d.since ≤ a.recorded ∧ a.recorded ≤ now := by
  cases h : o.assent <;> simp [accepted, h] at ok ⊢
  exact ok

theorem owner_changes_iff (d : Duty) (o : Offer) (now : Nat) :
    (transfer d o now).work.owner ≠ d.work.owner ↔ qualifies d o now = true := by
  cases h : qualifies d o now with
  | false => simp [transfer, h]
  | true =>
    have ne := (accepted_scope d o now ((four_conditions d o now).mp h).1).1
    simp [transfer, h, Office.pass, ne]

/-- Checking the endpoints suffices because a mandate is one interval
with at most one permanent revocation. -/
theorem authority_through_finish (d : Duty) (who now : Nat) (r : Resources)
    (ok : authorized d who now r = true) :
    ∃ g, r.grant = some g ∧ g.recorded ≤ now ∧
      ∀ tick, now ≤ tick → tick ≤ now + d.service →
        InForce g.mandate (task d who) tick := by
  cases h : r.grant with
  | none => simp [authorized, h] at ok
  | some g =>
    simp only [authorized, h, Bool.and_eq_true, decide_eq_true_eq, live_iff] at ok
    obtain ⟨⟨seen, first⟩, last⟩ := ok
    refine ⟨g, rfl, seen, ?_⟩
    intro tick lo hi
    exact ⟨first.1, Nat.le_trans first.2.1 lo, Nat.le_trans hi last.2.2.1,
      fun t revoked => Nat.lt_of_le_of_lt hi (last.2.2.2 t revoked)⟩

theorem no_late_transfer (d : Duty) (o : Offer) (now : Nat)
    (late : d.work.due < now + d.service) : transfer d o now = d := by
  apply sender_retains
  intro ok
  have time := ok.2.2.2
  simp only [timely, decide_eq_true_eq] at time
  exact (Nat.not_le_of_lt late) time.2.2.2

/-- A list of attempts can change who answers, never the underlying promise. -/
def attempts (d : Duty) : List (Offer × Nat) → Duty
  | [] => d
  | (o, t) :: rest => attempts (transfer d o t) rest

theorem chain_preserves_work (d : Duty) (xs : List (Offer × Nat)) :
    let last := attempts d xs
    last.work.due = d.work.due ∧ last.work.objections = d.work.objections ∧
    last.work.losses = d.work.losses ∧ last.matter = d.matter ∧
    last.revision = d.revision ∧ last.service = d.service ∧ last.backup = d.backup ∧
    d.serial ≤ last.serial ∧ d.since ≤ last.since := by
  induction xs generalizing d with
  | nil => exact ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, Nat.le_refl _, Nat.le_refl _⟩
  | cons pair xs ih =>
    obtain ⟨o, t⟩ := pair
    have tail := ih (transfer d o t)
    have serial : d.serial ≤ (transfer d o t).serial := by
      unfold transfer
      split <;> simp
    have clock : d.since ≤ (transfer d o t).since := by
      unfold transfer
      split
      · rename_i h
        have good := ((four_conditions d o t).mp h).2.2.2
        simp only [timely, decide_eq_true_eq] at good
        exact good.1
      · exact Nat.le_refl _
    obtain ⟨a,b,c,e,f,g,k,i,j⟩ := tail
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, Nat.le_trans serial i, Nat.le_trans clock j⟩
    all_goals simp only [attempts]
    all_goals first | rw [a] | rw [b] | rw [c] | rw [e] | rw [f] | rw [g] | rw [k]
    all_goals unfold transfer
    all_goals split <;> rfl

/-- Even if the same offices exchange jobs again, this acceptance is spent. -/
theorem no_replay (d : Duty) (o : Offer) (now later : Nat)
    (xs : List (Offer × Nat)) (ok : qualifies d o now = true) :
    let laterDuty := attempts (transfer d o now) xs
    transfer laterDuty o later = laterDuty := by
  let next := transfer d o now
  let current := attempts next xs
  have inc : next.serial = d.serial + 1 := by simp [next, transfer, ok]
  have mono : next.serial ≤ current.serial :=
    (chain_preserves_work next xs).2.2.2.2.2.2.2.1
  change transfer current o later = current
  apply sender_retains
  intro again
  obtain ⟨_, a, ha, _, _, old, _, _⟩ :=
    accepted_scope d o now ((four_conditions d o now).mp ok).1
  obtain ⟨_, b, hb, _, _, fresh, _, _⟩ := accepted_scope current o later again.1
  have eq : a = b := Option.some.inj (ha.symm.trans hb)
  subst b
  omega

end Eosphorus.Continuity

#print axioms Eosphorus.Continuity.live_iff
#print axioms Eosphorus.Continuity.four_conditions
#print axioms Eosphorus.Continuity.sender_retains
#print axioms Eosphorus.Continuity.accepted_scope
#print axioms Eosphorus.Continuity.owner_changes_iff
#print axioms Eosphorus.Continuity.authority_through_finish
#print axioms Eosphorus.Continuity.no_late_transfer
#print axioms Eosphorus.Continuity.chain_preserves_work
#print axioms Eosphorus.Continuity.no_replay

namespace Eosphorus.Continuity

/-- A supplied record of actual arrival, scoped to the service. Record time
and event time are distinct. This single-receipt example assumes authenticity. -/
structure Receipt where
  matter : Nat
  revision : Nat
  arrived : Nat
  recorded : Nat

inductive Delivery where
  | unknown | onTime | late
  deriving DecidableEq, Repr

def delivery (d : Duty) (now : Nat) (evidence : Option Receipt) : Delivery :=
  match evidence with
  | none => .unknown
  | some r =>
    if r.matter = d.matter ∧ r.revision = d.revision ∧
        r.arrived ≤ r.recorded ∧ r.recorded ≤ now then
      if r.arrived ≤ d.work.due then .onTime else .late
    else .unknown

inductive FollowUp where
  | invalid | monitor | reviewBackup | primaryOnly | escalate | checkLoss
  deriving DecidableEq, Repr

/-- Review the backup at its last possible start even if the main plan looks
viable. An early loss of readiness calls for an immediate check. Reviewing
a plan never dispatches anyone or confers authority. -/
def followUp (d : Duty) (now : Nat) (r : Resources) (record : Option Receipt) :
    FollowUp :=
  if now < d.since ∨ d.backup = 0 then .invalid
  else if delivery d now record ≠ .unknown then .checkLoss
  else if now + d.backup = d.work.due then .reviewBackup
  else if now + d.backup < d.work.due then
    if viable d d.work.owner now r then .monitor else .reviewBackup
  else if viable d d.work.owner now r then .primaryOnly else .escalate

theorem last_backup_check (d : Duty) (now : Nat) (r : Resources) (record : Option Receipt)
    (current : d.since ≤ now) (positive : 0 < d.backup)
    (openRide : delivery d now record = .unknown)
    (last : now + d.backup = d.work.due) :
    followUp d now r record = .reviewBackup := by
  simp [followUp, Nat.not_lt_of_ge current, Nat.ne_of_gt positive, openRide, last]

theorem lost_backup_escalates (d : Duty) (now : Nat) (r : Resources) (record : Option Receipt)
    (current : d.since ≤ now) (positive : 0 < d.backup)
    (openRide : delivery d now record = .unknown)
    (missed : d.work.due < now + d.backup)
    (failed : viable d d.work.owner now r = false) :
    followUp d now r record = .escalate := by
  simp [followUp, Nat.not_lt_of_ge current, Nat.ne_of_gt positive, openRide,
    Nat.ne_of_gt missed, Nat.not_lt_of_ge (Nat.le_of_lt missed), failed]

theorem future_receipt_is_unknown (d : Duty) (now : Nat) (rec : Receipt)
    (future : now < rec.recorded) :
    delivery d now (some rec) = .unknown := by
  simp [delivery, Nat.not_le_of_lt future]

theorem transfer_cannot_change_delivery (d : Duty) (o : Offer)
    (handoff now : Nat) (record : Option Receipt) :
    delivery (transfer d o handoff) now record = delivery d now record := by
  unfold transfer
  split <;> rfl

end Eosphorus.Continuity

#print axioms Eosphorus.Continuity.last_backup_check
#print axioms Eosphorus.Continuity.lost_backup_escalates
#print axioms Eosphorus.Continuity.future_receipt_is_unknown
#print axioms Eosphorus.Continuity.transfer_cannot_change_delivery

namespace Eosphorus.Continuity

/-- Loss exactly at the planned finish is already too early. -/
theorem lost_capacity_blocks (d : Duty) (o : Offer) (now t : Nat) (s : Staffing)
    (evidence : o.resources.staff = some s) (lost : s.lostAt = some t)
    (byFinish : t ≤ now + d.service) : transfer d o now = d := by
  apply sender_retains
  simp [capacity, staffed, evidence, intact, lost, Nat.not_lt_of_ge byFinish]

/-- A subsequent failure cannot silently send the job back. It takes a new
qualifying transfer to move the duty off the accepting office. -/
theorem failed_reassignment_keeps_successor (d : Duty) (o other : Offer)
    (now later : Nat) (ok : qualifies d o now = true)
    (rejected : qualifies (transfer d o now) other later = false) :
    (transfer (transfer d o now) other later).work.owner = o.successor := by
  rw [transfer, if_neg (by simp [rejected])]
  simp [transfer, ok, Office.pass]

end Eosphorus.Continuity

#print axioms Eosphorus.Continuity.lost_capacity_blocks
#print axioms Eosphorus.Continuity.failed_reassignment_keeps_successor

namespace Eosphorus.Continuity
open Eosphorus.Office

/-- Projecting the concrete witnesses matters. Each desk having a time of
its own would be weaker than coverage at the chosen common time. -/
theorem shared_dispatch (d : Duty) (o : Offer) (now : Nat)
    (ok : qualifies d o now = true) :
    ∀ k ∈ d.needs, ∃ w ∈ o.resources.access, w.act = task d o.successor ∧
      w.key = k ∧ w.recorded ≤ now ∧ w.first ≤ now ∧ now ≤ w.last := by
  have cap := ((four_conditions d o now).mp ok).2.2.1
  simp [capacity] at cap
  exact cap.2

/-- One necessary key is gone before another can be obtained. Even with
unlimited staff and a later deadline, no dispatch time works for this offer. -/
theorem disjoint_windows (d : Duty) (o : Offer) (early late cut : Nat)
    (needEarly : early ∈ d.needs) (needLate : late ∈ d.needs)
    (ends : ∀ w ∈ o.resources.access, w.act = task d o.successor →
      w.key = early → w.last ≤ cut)
    (starts : ∀ w ∈ o.resources.access, w.act = task d o.successor →
      w.key = late → cut < w.first) :
    ∀ now, transfer d o now = d := by
  intro now
  have impossible : ¬ qualifies d o now = true := by
    intro ok
    obtain ⟨u, hu, au, ku, _, _, hi⟩ := shared_dispatch d o now ok early needEarly
    obtain ⟨v, hv, av, kv, _, lo, _⟩ := shared_dispatch d o now ok late needLate
    exact (Nat.not_lt_of_ge (Nat.le_trans hi (ends u hu au ku)))
      (Nat.lt_of_lt_of_le (starts v hv av kv) lo)
  simp [transfer, impossible]

/-- A channel restriction affects contact. It is not withdrawal of service. -/
def stopCalls (d : Duty) : Duty := { d with callsStopped := true }

structure PhoneConsent where
  act : Act
  first : Nat
  last : Nat

/-- An ordinary follow-up call needs its own supplied, scoped consent.
This checks just that condition. It is not general permission to contact. -/
def withinPhoneConsent (d : Duty) (now : Nat) (p : Option PhoneConsent) : Bool :=
  match p with
  | none => false
  | some c => !d.callsStopped && decide (d.since ≤ now ∧ c.act = task d d.work.owner ∧
      c.first ≤ now ∧ now ≤ c.last)

theorem stop_commutes (d : Duty) (o : Offer) (now : Nat) :
    transfer (stopCalls d) o now = stopCalls (transfer d o now) := by
  have same : qualifies (stopCalls d) o now = qualifies d o now := rfl
  unfold transfer
  rw [same]
  split <;> rfl

theorem refusal_keeps_review (d : Duty) (now : Nat) (r : Resources) (e : Option Receipt) :
    followUp (stopCalls d) now r e = followUp d now r e := by rfl

theorem chain_preserves_limits (d : Duty) (xs : List (Offer × Nat)) :
    (attempts d xs).needs = d.needs ∧
    (attempts d xs).callsStopped = d.callsStopped := by
  induction xs generalizing d with
  | nil => exact ⟨rfl, rfl⟩
  | cons pair xs ih =>
    obtain ⟨o, t⟩ := pair
    obtain ⟨keys, calls⟩ := ih (transfer d o t)
    simp only [attempts, keys, calls]
    unfold transfer
    split <;> exact ⟨rfl, rfl⟩

theorem no_calls_after_handoffs (d : Duty) (xs : List (Offer × Nat)) (now : Nat)
    (p : Option PhoneConsent) :
    withinPhoneConsent (attempts (stopCalls d) xs) now p = false := by
  have stopped := (chain_preserves_limits (stopCalls d) xs).2
  rw [show (stopCalls d).callsStopped = true from rfl] at stopped
  cases p <;> simp [withinPhoneConsent, stopped]

end Eosphorus.Continuity

#print axioms Eosphorus.Continuity.shared_dispatch
#print axioms Eosphorus.Continuity.disjoint_windows
#print axioms Eosphorus.Continuity.stop_commutes
#print axioms Eosphorus.Continuity.refusal_keeps_review
#print axioms Eosphorus.Continuity.chain_preserves_limits
#print axioms Eosphorus.Continuity.no_calls_after_handoffs

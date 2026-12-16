import Eosphorus

/-!
Book II. Who owes the next call? We study an open task. The office answerable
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

structure Resources where
  grant : Option Grant
  staff : Option Staffing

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

def timely (d : Duty) (now : Nat) : Bool :=
  decide (d.since ≤ now ∧ 0 < d.service ∧ now + d.service ≤ d.work.due)

/-- Starting now, with the entire service still to do. -/
def viable (d : Duty) (who now : Nat) (r : Resources) : Bool :=
  authorized d who now r && staffed d who now r && timely d now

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
      staffed d o.successor now o.resources = true ∧ timely d now = true := by
  simp [qualifies, viable, and_assoc]

theorem sender_retains (d : Duty) (o : Offer) (now : Nat)
    (missing : ¬ (accepted d o now = true ∧
      authorized d o.successor now o.resources = true ∧
      staffed d o.successor now o.resources = true ∧ timely d now = true)) :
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
  exact (Nat.not_le_of_lt late) time.2.2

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

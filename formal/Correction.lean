import Power

set_option autoImplicit false
namespace Eosphorus.Correction
open Eosphorus.Power Eosphorus.Relations

inductive Channel where
  | phone | inbox
  deriving DecidableEq

/-- One use only, sending this correction. -/
structure Scope where
  person : Nat
  office : Nat
  event : Nat
  channel : Channel
  deriving DecidableEq

structure Choice where
  scope : Scope
  day : Nat
  last : Nat
  freeAssent : Bool
  deriving DecidableEq

/-- A refusal or unresolved conflict is a stop. Rejoining alone supplies no assent.
The history is the set of records available at the time of the check. -/
def permits (s : Scope) (now : Nat) (history : List Choice) : Bool :=
  history.any fun c =>
    decide (c.scope = s ∧ c.day ≤ now ∧ now ≤ c.last) && c.freeAssent &&
    history.all fun d => decide (d.scope = s → d.day ≤ now → c.day ≤ d.day → d = c)
theorem newer_assent_required (s : Scope) (now : Nat) (history : List Choice)
    (stop : Choice) (present : stop ∈ history) (same : stop.scope = s)
    (effective : stop.day ≤ now) (no : stop.freeAssent = false)
    (allowed : permits s now history = true) :
    ∃ c ∈ history, c.scope = s ∧ stop.day < c.day ∧ c.day ≤ now ∧ c.freeAssent = true := by
  obtain ⟨c, mem, good⟩ := List.any_eq_true.mp allowed
  simp only [Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at good
  refine ⟨c, mem, good.1.1.1, ?_, good.1.1.2.1, good.1.2⟩
  apply Nat.lt_of_not_ge
  intro le
  have eq := good.2 stop present same effective le
  rw [eq, good.1.2] at no
  contradiction

structure Posting where
  event : Nat
  claim : Claim
  revision : Nat
  issued : Nat
  checked : Bool

structure Receipt where
  event : Nat
  person : Nat
  received : Nat
  recorded : Nat
  usable : Option Bool

def acknowledged (p : Posting) (who now : Nat) (r : Receipt) : Bool :=
  decide (r.event = p.event ∧ r.person = who ∧ p.issued ≤ r.received ∧
    r.received ≤ r.recorded ∧ r.recorded ≤ now)

def timely (p : Posting) (who now cutoff : Nat) (rs : List Receipt) : Bool :=
  p.checked && rs.any fun r =>
    acknowledged p who now r && decide (r.received < cutoff ∧ r.usable = some true)

def coverage (p : Posting) (audience : Option (List Nat)) (now cutoff : Nat)
    (rs : List Receipt) : Option Bool :=
  audience.map fun people => people.all fun who => timely p who now cutoff rs

theorem coverage_witness (p : Posting) (people : List Nat) (now cutoff who : Nat)
    (rs : List Receipt) (listed : who ∈ people)
    (ok : coverage p (some people) now cutoff rs = some true) :
    ∃ r ∈ rs, r.person = who ∧ r.event = p.event ∧ r.recorded ≤ now ∧
      r.received < cutoff ∧ r.usable = some true := by
  simp only [coverage, Option.map, Option.some.injEq, List.all_eq_true] at ok
  have h := ok who listed
  simp only [timely, Bool.and_eq_true, List.any_eq_true, acknowledged, decide_eq_true_eq] at h
  obtain ⟨r, mem, ⟨event, person, _, _, known⟩, early, usable⟩ := h.2
  exact ⟨r, mem, person, event, known, early, usable⟩

theorem missing_recipient (p : Posting) (people : List Nat) (now cutoff who : Nat)
    (rs : List Receipt) (listed : who ∈ people) (missing : ∀ r ∈ rs, r.person ≠ who) :
    coverage p (some people) now cutoff rs ≠ some true := by
  intro ok
  obtain ⟨r, mem, person, _⟩ := coverage_witness p people now cutoff who rs listed ok
  exact missing r mem person

/-- A specific old decision needs the matching revision at its own desk. -/
def reviewed (p : Posting) (book : Register) (d : Decision) (fix : Notice) (now : Nat) : Bool :=
  p.checked && decide (p.claim = fix.claim ∧ p.revision = fix.revision) &&
    relies book d && delivered book d fix now && reconsidered book d fix now

theorem pending_blocks_review (p : Posting) (book : Register) (d : Decision)
    (fix : Notice) (now : Nat) (waiting : pending book d fix now = true) :
    reviewed p book d fix now = false := by
  cases h : reconsidered book d fix now
  · simp [reviewed, h]
  · simp [pending, h] at waiting

theorem undelivered_is_unfinished (p : Posting) (book : Register) (d : Decision)
    (fix : Notice) (now : Nat) (missing : delivered book d fix now = false) :
    pending book d fix now = false ∧ reviewed p book d fix now = false := by
  simp [pending, reviewed, missing]

end Eosphorus.Correction
#print axioms Eosphorus.Correction.newer_assent_required
#print axioms Eosphorus.Correction.coverage_witness
#print axioms Eosphorus.Correction.missing_recipient
#print axioms Eosphorus.Correction.pending_blocks_review
#print axioms Eosphorus.Correction.undelivered_is_unfinished

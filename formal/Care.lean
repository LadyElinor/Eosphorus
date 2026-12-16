import Continuity

/-! CARE-001. Competing accounts of one credit, never additive installments.
The case file supplies authenticated reports and at most one proposed ruling. -/
set_option autoImplicit false
namespace Eosphorus.Care
open Eosphorus.Continuity

structure Award where
  matter : Nat
  revision : Nat
  person : Nat
  amount : Nat
  deriving DecidableEq

structure Credit where
  amount : Nat
  arrived : Nat
  deriving DecidableEq

structure Report where
  award : Award
  origin : Nat
  credit : Credit
  filed : Nat
  deriving DecidableEq

def visible (a : Award) (now : Nat) (xs : List Report) : List Report :=
  xs.filter fun r => decide (r.award = a ∧ r.credit.arrived ≤ r.filed ∧ r.filed ≤ now)

theorem later_filing (a : Award) (now : Nat) (xs : List Report) (r : Report)
    (late : now < r.filed) : visible a now (r :: xs) = visible a now xs := by
  simp [visible, Nat.not_le_of_gt late]

inductive Finding where
  | unknown | disputed | agreed (credit : Credit)
  deriving DecidableEq

def raw : List Report → Finding
  | [] => .unknown
  | r :: rs => if rs.all (fun s => decide (s.credit = r.credit))
    then .agreed r.credit else .disputed

theorem conflict (xs : List Report) (r s : Report) (hr : r ∈ xs) (hs : s ∈ xs)
    (differ : r.credit ≠ s.credit) : raw xs = .disputed := by
  cases xs with
  | nil => simp at hr
  | cons x tail =>
    rw [raw]
    split
    · rename_i agree
      have same (z : Report) (hz : z ∈ x :: tail) : z.credit = x.credit := by
        rcases List.mem_cons.mp hz with eq | mem
        · rw [eq]
        · exact of_decide_eq_true (List.all_eq_true.mp agree z mem)
      exact False.elim (differ ((same r hr).trans (same s hs).symm))
    · rfl

structure Ruling where
  reviewer : Nat
  issued : Nat
  filed : Nat
  basis : List Report
  result : Credit
  deriving DecidableEq

def covers (xs ys : List Report) : Bool :=
  xs.all (fun x => decide (x ∈ ys)) && ys.all (fun y => decide (y ∈ xs))

/-- The reviewer and independence of its mandate are supplied for this award.
Use exact evidence available at issue and check again against today's file. -/
def valid (xs : List Report) (reader now : Nat) (v : Ruling) : Bool :=
  decide (v.reviewer = reader ∧ v.result.arrived ≤ v.issued ∧
    v.issued ≤ v.filed ∧ v.filed ≤ now) &&
  xs.all (fun r => decide (r.filed ≤ v.issued)) && covers xs v.basis

def resolve (xs : List Report) (reader now : Nat) (v : Option Ruling) : Finding :=
  match raw xs, v with
  | .disputed, some vote =>
    if valid xs reader now vote then .agreed vote.result else .disputed
  | status, _ => status

theorem omitted_report_reopens (xs : List Report) (reader now : Nat) (v : Ruling)
    (dispute : raw xs = .disputed) (r : Report) (present : r ∈ xs)
    (missing : r ∉ v.basis) : resolve xs reader now (some v) = .disputed := by
  have bad : ¬ valid xs reader now v = true := by
    intro ok
    simp only [valid, covers, Bool.and_eq_true] at ok
    exact missing (of_decide_eq_true (List.all_eq_true.mp ok.2.1 r present))
  simp [resolve, dispute, bad]

inductive Balance where
  | unknown | disputed | short (remaining : Nat) | exactCredit | excess (surplus : Nat)
  deriving DecidableEq

def balance (amount : Nat) : Finding → Balance
  | .unknown => .unknown
  | .disputed => .disputed
  | .agreed c =>
    if c.amount < amount then .short (amount - c.amount)
    else if c.amount = amount then .exactCredit else .excess (c.amount - amount)

/-- No optional single amount preserves a dispute under the ordinary reading. -/
def single (amount : Nat) : Option Nat → Balance
  | none => .unknown
  | some n => balance amount (.agreed ⟨n, 0⟩)

theorem no_dispute_projection (amount : Nat) (net : Option Nat) :
    single amount net ≠ .disputed := by
  cases net with
  | none => simp [single]
  | some n =>
    simp only [single, balance]
    split
    · simp
    · split <;> simp

structure Case where
  duty : Duty
  person : Nat
  amount : Nat
  reviewer : Nat
  reviewDue : Nat
  reports : List Report
  ruling : Option Ruling
  deriving DecidableEq

def award (c : Case) : Award :=
  ⟨c.duty.matter, c.duty.revision, c.person, c.amount⟩

def finding (c : Case) (now : Nat) : Finding :=
  resolve (visible (award c) now c.reports) c.reviewer now c.ruling

/-- No payer may take over the independent reviewer's seat by handoff.
The standing review date cannot be extended by a transfer. -/
def handoff (c : Case) (o : Offer) (t : Nat) : Case :=
  if o.successor = c.reviewer ∨ c.reviewDue < t then c
  else { c with duty := transfer c.duty o t }

theorem reviewer_protected (c : Case) (o : Offer) (t : Nat)
    (collision : o.successor = c.reviewer) : handoff c o t = c := by
  simp [handoff, collision]

theorem separate_after (c : Case) (o : Offer) (t : Nat)
    (sep : c.duty.work.owner ≠ c.reviewer) :
    (handoff c o t).duty.work.owner ≠ (handoff c o t).reviewer := by
  unfold handoff
  split
  · exact sep
  · rename_i ok
    simp only [transfer]
    split
    · exact fun h => ok (Or.inl h)
    · exact sep

def chain (c : Case) : List (Offer × Nat) → Case
  | [] => c
  | p :: xs => chain (handoff c p.1 p.2) xs

/-- Hold evidence and observation time fixed. Transfer alone changes neither
the assessment nor the list of objections awaiting a reader. -/
theorem chain_preserves (c : Case) (xs : List (Offer × Nat)) (now : Nat) :
    let d := chain c xs
    finding d now = finding c now ∧ d.reviewer = c.reviewer ∧
    d.reviewDue = c.reviewDue ∧ d.duty.work.due = c.duty.work.due ∧
    d.duty.work.objections = c.duty.work.objections ∧
    d.duty.work.losses = c.duty.work.losses ∧ d.duty.callsStopped = c.duty.callsStopped := by
  induction xs generalizing c with
  | nil => simp [chain]
  | cons p xs ih =>
    have step := ih (handoff c p.1 p.2)
    rw [chain]
    by_cases h : p.1.successor = c.reviewer ∨ c.reviewDue < p.2
    · simp only [handoff, if_pos h] at step ⊢
      exact step
    · by_cases ok : qualifies c.duty p.1 p.2 = true
      · simp only [handoff, if_neg h, transfer, if_pos ok] at step ⊢
        exact step
      · simp only [handoff, if_neg h, transfer, if_neg ok] at step ⊢
        exact step

structure Plan where
  payer : Nat
  amountStatus : Balance
  fullByDeadline : Option Bool
  reconciliation : Option Nat
  objections : List (Nat × Nat)
  reviewDue : Nat
  escalate : Bool
  deriving DecidableEq

def plan (c : Case) (now : Nat) : Plan :=
  let f := finding c now
  let b := balance c.amount f
  let timely := match f with
    | .agreed x => some (decide (c.amount ≤ x.amount ∧ x.arrived ≤ c.duty.work.due))
    | _ => none
  let reader := if b = .disputed then some c.reviewer else none
  let work := c.duty.work
  let pending := b != .exactCredit || !work.objections.isEmpty ||
    !work.losses.isEmpty || timely != some true
  ⟨work.owner, b, timely, reader, work.objections.map (fun id => (id, c.reviewer)),
   c.reviewDue, pending && decide (min c.reviewDue work.due ≤ now)⟩

/-- Query the current case only from its latest handoff onward. -/
def reviewAt (c : Case) (now : Nat) : Option Plan :=
  if now < c.duty.since then none else some (plan c now)

theorem every_objection (c : Case) (now id : Nat) (h : id ∈ c.duty.work.objections) :
    (id, c.reviewer) ∈ (plan c now).objections := by
  exact List.mem_map.mpr ⟨id, h, rfl⟩

theorem disputed_after_chain (c : Case) (xs : List (Offer × Nat)) (now : Nat)
    (disputed : finding c now = .disputed) :
    (plan (chain c xs) now).reconciliation = some c.reviewer := by
  have keep := chain_preserves c xs now
  simp [plan, keep.1, keep.2.1, disputed, balance]

end Eosphorus.Care
#print axioms Eosphorus.Care.later_filing
#print axioms Eosphorus.Care.conflict
#print axioms Eosphorus.Care.omitted_report_reopens
#print axioms Eosphorus.Care.no_dispute_projection
#print axioms Eosphorus.Care.reviewer_protected
#print axioms Eosphorus.Care.separate_after
#print axioms Eosphorus.Care.chain_preserves
#print axioms Eosphorus.Care.every_objection
#print axioms Eosphorus.Care.disputed_after_chain

import Continuity

set_option autoImplicit false
namespace Eosphorus.Warrants
open Eosphorus.Office Eosphorus.Continuity

inductive Move where
  | warn
  | protect (plan : Nat)
  | fault (person allegation : Nat)
  deriving DecidableEq

structure Proposal where
  act : Act
  move : Move
  deriving DecidableEq

structure File where
  subject : Proposal
  danger : Bool
  fit : Bool
  responsibility : Bool
  duty : Bool
  rights : Bool
  lossesScreened : Bool

def grounds (f : File) : Move → Bool
  | .warn => f.danger
  | .protect _ => f.danger && f.fit
  | .fault _ _ => f.danger && f.responsibility

structure Grant where
  mandate : Mandate
  move : Move

def passes (p : Proposal) (f : File) (g : Grant) (now : Nat) : Bool :=
  decide (f.subject = p ∧ g.move = p.move) &&
    live g.mandate p.act now && grounds f p.move &&
    f.duty && f.rights && f.lossesScreened

theorem exact_scope (p : Proposal) (f : File) (g : Grant) (now : Nat)
    (h : passes p f g now = true) :
    f.subject = p ∧ g.move = p.move ∧ InForce g.mandate p.act now := by
  simp only [passes, Bool.and_eq_true, decide_eq_true_eq, live_iff] at h
  obtain ⟨⟨⟨⟨⟨⟨subject, move⟩, valid⟩, _⟩, _⟩, _⟩, _⟩ := h
  exact ⟨subject, move, valid⟩

theorem different_revision (p : Proposal) (f : File) (g : Grant) (now : Nat)
    (different : g.mandate.act.revision ≠ p.act.revision) :
    passes p f g now ≠ true := by
  intro h
  exact different (congrArg Act.revision (exact_scope p f g now h).2.2.1)

theorem protection_needs_fit (a : Act) (plan now : Nat) (f : File) (g : Grant)
    (missing : f.fit = false) : passes ⟨a,.protect plan⟩ f g now = false := by
  simp [passes, grounds, missing]

theorem fault_needs_its_own_basis (a : Act) (who claim now : Nat) (f : File) (g : Grant)
    (missing : f.responsibility = false) :
    passes ⟨a,.fault who claim⟩ f g now = false := by
  simp [passes, grounds, missing]

structure Reply where
  subject : Proposal
  objection : Nat
  office : Nat
  arrived : Nat
  answered : Nat
  reasons : Option Nat
  couldChange : Bool
  granted : Bool

/-- One specified objection. A decision can be acted on immediately. -/
def opportunity (p : Proposal) (id vote duration deadline : Nat) (r : Reply) : Bool :=
  decide (r.subject = p ∧ r.objection = id ∧ r.office = p.act.officer ∧
    r.arrived ≤ r.answered ∧ r.answered < vote ∧ vote + duration ≤ deadline) &&
    r.reasons.isSome && r.couldChange

theorem reply_leaves_time (p : Proposal) (id vote duration deadline : Nat) (r : Reply)
    (h : opportunity p id vote duration deadline r = true) :
    r.answered + duration < deadline := by
  simp only [opportunity, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨_, _, _, _, early, enough⟩ := h.1.1
  exact Nat.lt_of_lt_of_le (Nat.add_lt_add_right early duration) enough

theorem no_useful_vote (p : Proposal) (id duration deadline : Nat) (r : Reply)
    (late : deadline ≤ r.answered + duration) :
    ¬ ∃ vote, opportunity p id vote duration deadline r = true := by
  rintro ⟨vote,h⟩
  exact Nat.not_lt_of_ge late (reply_leaves_time p id vote duration deadline r h)

theorem refusal_can_be_heard (p : Proposal) (id vote duration deadline : Nat) (r : Reply) :
    opportunity p id vote duration deadline {r with granted := false} =
    opportunity p id vote duration deadline {r with granted := true} := rfl

end Eosphorus.Warrants
#print axioms Eosphorus.Warrants.exact_scope
#print axioms Eosphorus.Warrants.different_revision
#print axioms Eosphorus.Warrants.protection_needs_fit
#print axioms Eosphorus.Warrants.fault_needs_its_own_basis
#print axioms Eosphorus.Warrants.reply_leaves_time
#print axioms Eosphorus.Warrants.no_useful_vote
#print axioms Eosphorus.Warrants.refusal_can_be_heard

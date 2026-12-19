import Succession
import Ride

/-! One outstanding operation. A receipt can arrive after the service.
The office changes. The identity of the service stays with the promise. -/
set_option autoImplicit false
namespace Eosphorus.UncertainEffect
open Eosphorus.Continuity Eosphorus.Succession

inductive History where | failed | credited
  deriving DecidableEq

/-- Before either receipt arrives the same dispatch appears in both records. -/
def inbox (_ : History) : Option Bool := none
def needsAnother (h : History) := decide (h = .failed)

theorem silence_cannot_decide :
    ¬ ∃ choose : Option Bool → Bool, ∀ h, choose (inbox h) = needsAnother h :=
  Eosphorus.no_decoder inbox needsAnother .failed .credited rfl (by decide)

structure Key where
  matter : Nat
  revision : Nat
  deriving DecidableEq

/-- The revision fixes the complete payload. One service per revision. -/
def key (s : Register) : Key := ⟨s.duty.matter, s.duty.revision⟩

theorem same_service (s : Register) (log : List (Offer × Nat)) :
    key (replay s log) = key s := by
  induction log generalizing s with
  | nil => rfl
  | cons e es ih =>
    change key (replay (step s e) es) = _
    rw [ih]
    unfold key step transfer
    split <;> rfl

inductive Finding where | silent | conflict | credited | fencedFailure | deduplicated
  deriving DecidableEq

/-- The trusted current provider check is bound to the record being approved.
The provider guarantees fencing or atomic same-key suppression through finish. -/
structure Check where
  service : Key
  evidence : Observation
  finding : Finding
  through : Nat

def retry (s : Register) (now : Nat) (r : Resources) (o : Observation)
    (a : Approval) (absence : Option Observation) (cover : Option Cover) (c : Check) : Bool :=
  readyNow s now r o a absence cover &&
    decide (c.service = key s ∧ c.evidence = o ∧ now + s.duty.service ≤ c.through ∧
      (c.finding = .fencedFailure ∨ c.finding = .deduplicated))

theorem old_approval_fails (s : Register) (x : Offer) (t now : Nat) (r : Resources)
    (o : Observation) (a : Approval) (absence : Option Observation) (cover : Option Cover)
    (c : Check) (old : a.basis.tenure = s.duty.serial) (passed : qualifies s.duty x t = true) :
    retry (step s (x,t)) now r o a absence cover c ≠ true := by
  intro ok
  exact retirement s x t now r o a old passed
    (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp ok).1).2

theorem silence_blocks (s : Register) (now : Nat) (r : Resources) (o : Observation)
    (a : Approval) (absence : Option Observation) (cover : Option Cover)
    (c : Check) (h : c.finding = .silent) : retry s now r o a absence cover c = false := by
  simp [retry, h]

/-- Model a single provider's atomic check and insert. The lack of a
duplicate follows from this operation, never from a consumer's timeout. -/
def submit (seen : List Key) (k : Key) := if k ∈ seen then seen else k :: seen

theorem no_duplicate (seen log : List Key) (ok : seen.Nodup) :
    (log.foldl submit seen).Nodup := by
  induction log generalizing seen with
  | nil => exact ok
  | cons k ks ih =>
    apply ih
    unfold submit
    split
    · exact ok
    · exact List.nodup_cons.mpr ⟨by assumption,ok⟩

theorem late_original_inert (s : Register) (xs : List (Offer × Nat)) (seen : List Key) :
    submit (submit seen (key (replay s xs))) (key s) = submit seen (key (replay s xs)) := by
  rw [same_service]
  by_cases h : key s ∈ seen <;> simp [submit, h]

section
open Eosphorus.Ride
private def regional := replay ⟨stopCalls initial,6⟩ [(offer,5)]
private def obs : Observation := ⟨trip,1,52,5⟩
private def paper : Approval := ⟨obs,5,8⟩
private def checked (f : Finding) : Check := ⟨key regional,obs,f,8⟩
private def eligible (c : Check) := retry regional 6 ready obs paper none none c
example : (List.map (fun f => eligible (checked f))
    [.silent,.conflict,.credited,.fencedFailure,.deduplicated]) =
    [false,false,false,true,true] := by decide
example : eligible {checked .deduplicated with through := 7} = false := by decide
example : eligible {checked .deduplicated with service := ⟨7,4⟩} = false := by decide
example : eligible {checked .deduplicated with evidence := {obs with record := 53}} = false := by decide
example : retry regional 6 (withdrawn 6) obs paper none none (checked .deduplicated) = false := by decide
example : retry regional 6 ready obs paper (some obs) none (checked .deduplicated) = false := by decide
end
end Eosphorus.UncertainEffect
#print axioms Eosphorus.UncertainEffect.silence_cannot_decide
#print axioms Eosphorus.UncertainEffect.same_service
#print axioms Eosphorus.UncertainEffect.old_approval_fails
#print axioms Eosphorus.UncertainEffect.silence_blocks
#print axioms Eosphorus.UncertainEffect.no_duplicate
#print axioms Eosphorus.UncertainEffect.late_original_inert

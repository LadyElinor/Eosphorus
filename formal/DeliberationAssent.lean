import Std

namespace Eosphorus.DeliberationAssent

inductive Position where
  | support | oppose | abstain
  deriving DecidableEq, Repr

/-- A supplied explicit final response to a particular matter, revision and
    window; verified does not mean that consent was free or the claim true. -/
structure Response where
  reviewer : Nat
  matter : Nat
  revision : Nat
  day : Nat
  position : Position
  verified : Bool
  deriving DecidableEq, Repr

structure Scope where
  matter : Nat
  revision : Nat
  opened : Nat
  closed : Nat
  deriving DecidableEq, Repr

def validSupport (s : Scope) (roster : List Nat) (r : Response) : Bool :=
  decide (r.reviewer ∈ roster ∧ r.matter = s.matter ∧ r.revision = s.revision ∧
    s.opened ≤ r.day ∧ r.day ≤ s.closed ∧ r.position = .support ∧ r.verified = true)

/-- Only for a claim of documented unanimous support from a checked,
    nonempty roster and a checked inventory of current final responses.
    Do not include superseded first readings as final responses. -/
def unanimous (checked : Bool) (s : Scope) (roster : List Nat) (rs : List Response) : Bool :=
  checked && (!roster.isEmpty && (rs.all (validSupport s roster) &&
    roster.all (fun p => rs.any (fun r => r.reviewer == p))))

theorem valid_support_scope (s : Scope) (roster : List Nat) (r : Response)
    (h : validSupport s roster r = true) :
    r.reviewer ∈ roster ∧ r.matter = s.matter ∧ r.revision = s.revision ∧
    s.opened ≤ r.day ∧ r.day ≤ s.closed ∧ r.position = .support ∧ r.verified = true := by
  exact of_decide_eq_true h

theorem unanimous_response_scope (checked : Bool) (s : Scope) (roster : List Nat)
    (rs : List Response) (r : Response) (hr : r ∈ rs)
    (h : unanimous checked s roster rs = true) :
    r.reviewer ∈ roster ∧ r.matter = s.matter ∧ r.revision = s.revision ∧
    s.opened ≤ r.day ∧ r.day ≤ s.closed ∧ r.position = .support ∧ r.verified = true := by
  simp only [unanimous, Bool.and_eq_true, List.all_eq_true] at h
  exact valid_support_scope s roster r (h.2.2.1 r hr)

theorem unanimous_covers_roster (checked : Bool) (s : Scope) (roster : List Nat)
    (rs : List Response) (p : Nat) (hp : p ∈ roster)
    (h : unanimous checked s roster rs = true) :
    ∃ r ∈ rs, r.reviewer = p ∧ r.position = .support := by
  simp only [unanimous, Bool.and_eq_true, List.all_eq_true, List.any_eq_true] at h
  obtain ⟨r, hr, he⟩ := h.2.2.2 p hp
  have hs := valid_support_scope s roster r (h.2.2.1 r hr)
  exact ⟨r, hr, by simpa using he, hs.2.2.2.2.2.1⟩

theorem contrary_final_response_blocks (checked : Bool) (s : Scope) (roster : List Nat)
    (rs : List Response) (r : Response) (hr : r ∈ rs) (hn : r.position ≠ .support) :
    unanimous checked s roster rs = false := by
  cases h : unanimous checked s roster rs with
  | false => rfl
  | true => exact False.elim (hn (unanimous_response_scope checked s roster rs r hr h).2.2.2.2.2.1)

theorem unchecked_or_empty_never_unanimous (s : Scope) (roster : List Nat) (rs : List Response) :
    unanimous false s roster rs = false ∧ unanimous true s [] rs = false := by
  exact ⟨rfl, rfl⟩

structure Packet where
  firstReadings : List (Nat × Position)
  recorder : Nat
  conclusion : Position
  finalResponses : List Response
  deriving DecidableEq, Repr

def summary (p : Packet) : List (Nat × Position) × Nat × Position :=
  (p.firstReadings, p.recorder, p.conclusion)

def scope : Scope := ⟨0,1,5,9⟩
def yesOne : Response := ⟨1,0,1,8,.support,true⟩
def yesTwo : Response := ⟨2,0,1,9,.support,true⟩
def first : List (Nat × Position) := [(1,.support),(2,.support)]
def complete : Packet := ⟨first,1,.support,[yesOne,yesTwo]⟩
def silent : Packet := ⟨first,1,.support,[yesOne]⟩
def dissent : Packet := ⟨first,1,.support,[yesOne,{yesTwo with position := .oppose}]⟩

theorem same_summary_different_unanimity :
    summary complete = summary silent ∧ summary complete = summary dissent ∧
    unanimous true scope [1,2] complete.finalResponses = true ∧
    unanimous true scope [1,2] silent.finalResponses = false ∧
    unanimous true scope [1,2] dissent.finalResponses = false := by decide

theorem no_first_reading_classifier
    (classify : List (Nat × Position) × Nat × Position → Bool)
    (a : classify (summary complete) = unanimous true scope [1,2] complete.finalResponses)
    (b : classify (summary silent) = unanimous true scope [1,2] silent.finalResponses) : False := by
  obtain ⟨same, _, yes, no, _⟩ := same_summary_different_unanimity
  rw [yes] at a
  rw [no, ← same, a] at b
  cases b

theorem stale_or_conflicted :
    unanimous true scope [1,2] [yesOne,{yesTwo with revision := 0}] = false ∧
    unanimous true scope [1,2] [yesOne,{yesTwo with day := 4}] = false ∧
    unanimous true scope [1,2] [yesOne,yesTwo,{yesTwo with position := .abstain}] = false := by decide

#print axioms valid_support_scope
#print axioms unanimous_response_scope
#print axioms unanimous_covers_roster
#print axioms contrary_final_response_blocks
#print axioms unchecked_or_empty_never_unanimous
#print axioms same_summary_different_unanimity
#print axioms no_first_reading_classifier
#print axioms stale_or_conflicted

end Eosphorus.DeliberationAssent

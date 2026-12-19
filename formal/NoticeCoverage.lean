import Std

namespace Eosphorus.NoticeCoverage

/-- A notice packet identifies a particular claim, content and version.
    Each requirement names the accepted recipients for one duty. The
    time bounds delimit that duty's effective decision window. -/
structure Requirement where
  packet : Nat
  recipients : List Nat
  opened : Nat
  deadline : Nat
  deriving DecidableEq, Repr

structure Receipt where
  packet : Nat
  recipient : Nat
  arrived : Nat
  verified : Bool
  deriving DecidableEq, Repr

def receiptMatches (q : Requirement) (r : Receipt) : Bool :=
  decide (q.packet = r.packet ∧ r.recipient ∈ q.recipients ∧
    q.opened ≤ r.arrived ∧ r.arrived ≤ q.deadline ∧ r.verified = true)

def covered (requirements : List Requirement) (mail : List Receipt) : Bool :=
  requirements.all fun q => mail.any (receiptMatches q)

/-- A matched record supports exactly the supplied packet, recipient and window. -/
theorem matched_scope (q : Requirement) (r : Receipt)
    (h : receiptMatches q r = true) :
    q.packet = r.packet ∧ r.recipient ∈ q.recipients ∧
    q.opened ≤ r.arrived ∧ r.arrived ≤ q.deadline ∧ r.verified = true := by
  exact of_decide_eq_true h

/-- If the supplied last actionable instant is strictly earlier than the
    decision, a matching receipt is strictly earlier as well. An equal
    timestamp cannot establish the order of events within that tick. -/
theorem matched_strictly_before (q : Requirement) (r : Receipt) (decision : Nat)
    (h : receiptMatches q r = true) (earlier : q.deadline < decision) :
    r.arrived < decision :=
  Nat.lt_of_le_of_lt (matched_scope q r h).2.2.2.1 earlier

/-- For fixed requirements, adding verified records never removes coverage.
    A change to the duty or to validation of an existing record is not an append. -/
theorem append_preserves_coverage (requirements : List Requirement)
    (mail more : List Receipt) (h : covered requirements mail = true) :
    covered requirements (mail ++ more) = true := by
  simp only [covered, List.all_eq_true, List.any_eq_true] at h ⊢
  intro q hq
  obtain ⟨r, hr, hm⟩ := h q hq
  exact ⟨r, List.mem_append.mpr (Or.inl hr), hm⟩

def safety : Requirement := ⟨1,[10,11],0,4⟩
def treasury : Requirement := ⟨1,[20],0,4⟩
def duties : List Requirement := [safety,treasury]
def complete : List Receipt := [⟨1,10,2,true⟩,⟨1,20,2,true⟩]
def displaced : List Receipt := [⟨1,10,2,true⟩,⟨1,11,2,true⟩]

/-- The count, content, arrival day and verification flag can agree even
    though a required recipient is missing. -/
def officeSummary (mail : List Receipt) : List (Nat × Nat × Bool) :=
  mail.map fun r => (r.packet,r.arrived,r.verified)

theorem same_summary_different_coverage :
    officeSummary complete = officeSummary displaced ∧
    covered duties complete = true ∧ covered duties displaced = false := by
  decide

theorem no_summary_classifier (classify : List (Nat × Nat × Bool) → Bool)
    (a : classify (officeSummary complete) = covered duties complete)
    (b : classify (officeSummary displaced) = covered duties displaced) : False := by
  obtain ⟨same, yes, no⟩ := same_summary_different_coverage
  rw [yes] at a
  rw [no, ← same, a] at b
  cases b

theorem valid_alternate :
    covered duties [⟨1,11,4,true⟩,⟨1,20,4,true⟩] = true := by decide

theorem late_or_wrong_packet :
    covered duties [⟨1,10,2,true⟩,⟨1,20,5,true⟩] = false ∧
    covered duties [⟨1,10,2,true⟩,⟨2,20,2,true⟩] = false := by decide

#print axioms matched_scope
#print axioms matched_strictly_before
#print axioms append_preserves_coverage
#print axioms same_summary_different_coverage
#print axioms no_summary_classifier
#print axioms valid_alternate
#print axioms late_or_wrong_packet
end Eosphorus.NoticeCoverage

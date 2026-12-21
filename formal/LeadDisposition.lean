namespace Eosphorus.LeadDisposition

structure Lead where
  caseId : Nat
  questionId : Nat
  revision : Nat
  deriving DecidableEq

inductive Verdict where
  | openQuestion | supported | excluded | contested
  deriving DecidableEq

structure Receipt where
  lead : Lead
  verdict : Verdict
  checked : Bool

def Fits (r : Receipt) (lead : Lead) : Prop :=
  r.lead = lead ∧ r.checked = true

def Terminal (v : Verdict) : Prop :=
  v = .supported ∨ v = .excluded

/-- All checked receipts in the supplied current snapshot agree.
This does not determine actual evidence quality or lawful finality. -/
def Resolution (lead : Lead) (receipts : List Receipt) (choice : Verdict) : Prop :=
  Terminal choice ∧
  (∃ r, r ∈ receipts ∧ Fits r lead ∧ r.verdict = choice) ∧
  (∀ r, r ∈ receipts → Fits r lead → r.verdict = choice)

theorem resolution_requires_bound_receipt {lead : Lead} {rs : List Receipt}
    {v : Verdict} (h : Resolution lead rs v) :
    ∃ r, r ∈ rs ∧ Fits r lead ∧ r.verdict = v :=
  h.2.1

theorem resolution_unique {lead : Lead} {rs : List Receipt} {a b : Verdict}
    (ha : Resolution lead rs a) (hb : Resolution lead rs b) : a = b := by
  obtain ⟨r, hr, hf, hv⟩ := ha.2.1
  exact hv.symm.trans (hb.2.2 r hr hf)

theorem wrong_revision_blocks {r : Receipt} {lead : Lead}
    (h : r.lead.revision ≠ lead.revision) : ¬ Fits r lead := by
  intro fit
  exact h (congrArg Lead.revision fit.1)

theorem unchecked_blocks {r : Receipt} {lead : Lead}
    (h : r.checked = false) : ¬ Fits r lead := by
  intro fit
  have bad : false = true := h.symm.trans fit.2
  contradiction

theorem resolution_no_conflicting_receipt {lead : Lead} {rs : List Receipt}
    {v : Verdict} (h : Resolution lead rs v) {r : Receipt}
    (hr : r ∈ rs) (hf : Fits r lead) (hd : r.verdict ≠ v) : False :=
  hd (h.2.2 r hr hf)

def first : Lead := ⟨1, 1, 1⟩
def sibling : Lead := ⟨1, 2, 1⟩
def exampleReceipt : Receipt := ⟨first, .supported, true⟩

theorem same_case_counterexample :
    first.caseId = sibling.caseId ∧ Fits exampleReceipt first ∧
    ¬ Fits exampleReceipt sibling := by
  unfold Fits exampleReceipt first sibling
  decide

#print axioms resolution_requires_bound_receipt
#print axioms resolution_unique
#print axioms wrong_revision_blocks
#print axioms unchecked_blocks
#print axioms resolution_no_conflicting_receipt
#print axioms same_case_counterexample

end Eosphorus.LeadDisposition

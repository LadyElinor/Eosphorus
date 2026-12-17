namespace Eosphorus.Regression

/-- A report keeps execution status separate from the number of comparisons
that disagreed.  It does not represent the quality of the expectations. -/
structure Report where
  mismatches : Nat
  exitCode : Nat
deriving DecidableEq, Repr

def ProcessSucceeded (report : Report) : Prop :=
  report.exitCode = 0

def ComparisonsClean (report : Report) : Prop :=
  report.mismatches = 0

/-- A deliberately narrow regression gate requires both conditions. -/
def GateOpen (report : Report) : Prop :=
  ProcessSucceeded report ∧ ComparisonsClean report

instance (report : Report) : Decidable (ProcessSucceeded report) := by
  unfold ProcessSucceeded
  infer_instance

instance (report : Report) : Decidable (ComparisonsClean report) := by
  unfold ComparisonsClean
  infer_instance

instance (report : Report) : Decidable (GateOpen report) := by
  unfold GateOpen
  infer_instance

/-- Process success does not imply that the comparisons were clean. -/
theorem zero_exit_can_report_mismatch :
    ∃ report : Report,
      ProcessSucceeded report ∧ ¬ ComparisonsClean report := by
  exact ⟨⟨1, 0⟩, rfl, by decide⟩

theorem gate_requires_process_success {report : Report}
    (openGate : GateOpen report) : ProcessSucceeded report := by
  exact openGate.1

theorem gate_requires_clean_comparisons {report : Report}
    (openGate : GateOpen report) : ComparisonsClean report := by
  exact openGate.2

theorem reported_mismatch_blocks_gate {report : Report}
    (mismatch : report.mismatches ≠ 0) : ¬ GateOpen report := by
  intro openGate
  exact mismatch openGate.2

theorem failed_process_blocks_gate {report : Report}
    (failed : report.exitCode ≠ 0) : ¬ GateOpen report := by
  intro openGate
  exact failed openGate.1

#print axioms zero_exit_can_report_mismatch
#print axioms gate_requires_process_success
#print axioms gate_requires_clean_comparisons
#print axioms reported_mismatch_blocks_gate
#print axioms failed_process_blocks_gate

end Eosphorus.Regression

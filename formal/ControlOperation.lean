namespace Eosphorus.ControlOperation

/-- A recorded statement, not a verified finding. -/
inductive Statement where
  | yes | no | unknown
  deriving DecidableEq, Repr

structure Scope where
  control : Nat
  period : Nat
  question : Nat
  deriving DecidableEq

structure Record where
  scope : Scope
  policy : Statement
  disclosure : Statement
  audit : Statement
  monitoring : Statement

def proxy (r : Record) : Statement × Statement × Statement :=
  (r.policy, r.disclosure, r.audit)

def reportedMonitoring (s : Scope) (r : Record) : Statement :=
  if s = r.scope then r.monitoring else .unknown

def exampleScope : Scope := ⟨1, 1, 1⟩

def exampleRecord (m : Statement) : Record :=
  ⟨exampleScope, .yes, .yes, .yes, m⟩

theorem policy_and_audit_not_reported_monitoring :
    proxy (exampleRecord .no) = (.yes, .yes, .yes) ∧
      reportedMonitoring exampleScope (exampleRecord .no) = .no := by decide

theorem same_proxy_different_answers :
    proxy (exampleRecord .yes) = proxy (exampleRecord .no) ∧
      reportedMonitoring exampleScope (exampleRecord .yes) ≠
        reportedMonitoring exampleScope (exampleRecord .no) := by decide

theorem no_proxy_only_query (q : Statement × Statement × Statement → Statement)
    (correct : ∀ r, q (proxy r) = reportedMonitoring r.scope r) : False := by
  have h₁ : q (.yes, .yes, .yes) = .yes := correct (exampleRecord .yes)
  have h₂ : q (.yes, .yes, .yes) = .no := correct (exampleRecord .no)
  have h : Statement.yes = Statement.no := h₁.symm.trans h₂
  cases h

theorem exact_scope_preserves_statement (r : Record) :
    reportedMonitoring r.scope r = r.monitoring := by
  simp [reportedMonitoring]

theorem different_scope_is_unknown (s : Scope) (r : Record)
    (h : s ≠ r.scope) : reportedMonitoring s r = .unknown := by
  simp [reportedMonitoring, h]

theorem unknown_not_negative : Statement.unknown ≠ Statement.no := by decide

#print axioms policy_and_audit_not_reported_monitoring
#print axioms same_proxy_different_answers
#print axioms no_proxy_only_query
#print axioms exact_scope_preserves_statement
#print axioms different_scope_is_unknown
#print axioms unknown_not_negative

end Eosphorus.ControlOperation

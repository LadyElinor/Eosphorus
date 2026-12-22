import ReformReview

set_option autoImplicit false
namespace Eosphorus.ReformReview.Cases
open Eosphorus.ReformReview

def ready : Review where
  now := 2
  nextReview := 3
  reviewDuration := 2
  lastStart := 5
  actAuthority := some true
  assumptionsChecked := some true
  transitionContinuity := some true
  waitBasis := some true
  interimContinuity := some true
  preservationWarrant := none
  preservationFeasible := some true

-- Both options can pass: the screen does not choose between them.
example : act ready = true ∧ wait ready = true ∧ preserve ready = false := by decide
-- A blocked wait cannot promote an unreviewed reform.
def neither : Review := { ready with assumptionsChecked := none, nextReview := 4 }
example : act neither = false ∧ wait neither = false := by decide
-- An independently warranted bridge may still be available.
def bridge : Review := { neither with preservationWarrant := some true }
example : preserve bridge = true ∧ act bridge = false ∧ wait bridge = false := by decide
-- Rejection of the reform cannot authorize indefinite or unjustified delay.
example : act {ready with transitionContinuity := some false} = false ∧
    wait {ready with waitBasis := none} = false := by decide
example : wait {ready with nextReview := 2} = false := by decide
example : wait {ready with reviewDuration := 0} = false := by decide
example : wait {ready with interimContinuity := none} = false := by decide
example : preserve {bridge with preservationFeasible := some false} = false := by decide
-- Exactly the last useful start remains inside the declared window.
example : act {ready with now := 5} = true := by decide
example : act {ready with now := 6} = false := by decide

end Eosphorus.ReformReview.Cases

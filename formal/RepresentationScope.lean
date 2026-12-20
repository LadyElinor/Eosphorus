import Std

namespace Eosphorus.RepresentationScope

structure Claim where
  actor : Nat
  principal : Nat
  role : Nat
  act : Nat
  occasion : Nat
deriving DecidableEq, Repr

structure Receipt where
  claim : Claim
  confirms : Bool
  independentlyChecked : Bool

inductive Status where
  | unknown | supported | refuted | conflict
deriving DecidableEq, Repr

def qualifies (c : Claim) (r : Receipt) : Bool :=
  r.independentlyChecked && decide (r.claim = c)

def hasPolarity (c : Claim) (p : Bool) (rs : List Receipt) : Bool :=
  rs.any (fun r => qualifies c r && decide (r.confirms = p))

def assess (c : Claim) (rs : List Receipt) : Status :=
  match hasPolarity c true rs, hasPolarity c false rs with
  | true, true => .conflict
  | true, false => .supported
  | false, true => .refuted
  | false, false => .unknown

def presented : Claim := ⟨1, 2, 3, 4, 5⟩
def genuine : Receipt := ⟨presented, true, true⟩
def denied : Receipt := ⟨presented, false, true⟩

theorem same_assertion_different_status :
    assess presented [genuine] = .supported ∧
    assess presented [denied] = .refuted ∧ assess presented [] = .unknown := by
  decide

theorem assertion_not_classifier (f : Claim → Status)
    (h₁ : f presented = assess presented [genuine])
    (h₂ : f presented = assess presented [denied]) : False := by
  have hs : f presented = Status.supported := h₁
  have hd : f presented = Status.refuted := h₂
  rw [hs] at hd
  cases hd

theorem mismatched (c : Claim) (r : Receipt) (h : r.claim ≠ c) :
    qualifies c r = false := by simp [qualifies, h]

theorem unchecked (c : Claim) (r : Receipt) (h : r.independentlyChecked = false) :
    qualifies c r = false := by simp [qualifies, h]

theorem checked_positive (c : Claim) (r : Receipt)
    (hc : r.claim = c) (hv : r.independentlyChecked = true)
    (hp : r.confirms = true) : assess c [r] = .supported := by
  simp [assess, hasPolarity, qualifies, hc, hv, hp]

theorem conflict_if_both (c : Claim) (rs : List Receipt)
    (hp : hasPolarity c true rs = true) (hn : hasPolarity c false rs = true) :
    assess c rs = .conflict := by simp [assess, hp, hn]

theorem conflict_not_majority :
    assess presented [genuine, genuine, genuine, denied] = .conflict := by decide

#print axioms same_assertion_different_status
#print axioms assertion_not_classifier
#print axioms mismatched
#print axioms unchecked
#print axioms checked_positive
#print axioms conflict_if_both
#print axioms conflict_not_majority

end Eosphorus.RepresentationScope

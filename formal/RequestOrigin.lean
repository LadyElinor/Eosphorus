namespace Eosphorus.RequestOrigin

inductive Origin where
  | independent | solicited | unknown
deriving DecidableEq, Repr

structure Request where
  issuer : Nat
  beneficiary : Nat
  subject : Nat
  day : Nat
deriving DecidableEq, Repr

structure History where
  request : Request
  origin : Origin
  substantiveBasis : Bool

structure Evidence where
  request : Request
  origin : Origin
  checked : Bool

def warranted (r : Request) (e : Option Evidence) : Origin :=
  match e with
  | none => .unknown
  | some e => if e.checked && decide (e.request = r) then e.origin else .unknown

def signed : Request := ⟨1, 2, 3, 19⟩
def first : History := ⟨signed, .independent, true⟩
def second : History := ⟨signed, .solicited, true⟩

theorem same_request : first.request = second.request := rfl

theorem different_origin : first.origin ≠ second.origin := by decide

/-- No rule using only the public request recovers both possible histories. -/
theorem endpoint_insufficient (classify : Request → Origin)
    (h₁ : classify first.request = first.origin)
    (h₂ : classify second.request = second.origin) : False := by
  exact different_origin (h₁.symm.trans h₂)

theorem without_evidence (r : Request) : warranted r none = .unknown := rfl

theorem unchecked (r : Request) (e : Evidence) (h : e.checked = false) :
    warranted r (some e) = .unknown := by simp [warranted, h]

theorem mismatched (r : Request) (e : Evidence) (h : e.request ≠ r) :
    warranted r (some e) = .unknown := by simp [warranted, h]

theorem checked_matching (r : Request) (e : Evidence)
    (hc : e.checked = true) (hm : e.request = r) :
    warranted r (some e) = e.origin := by simp [warranted, hc, hm]

/-- Solicitation is compatible with an actual substantive basis in this model. -/
theorem solicited_can_have_basis :
    second.origin = .solicited ∧ second.substantiveBasis = true := ⟨rfl, rfl⟩

#print axioms same_request
#print axioms different_origin
#print axioms endpoint_insufficient
#print axioms without_evidence
#print axioms unchecked
#print axioms mismatched
#print axioms checked_matching
#print axioms solicited_can_have_basis

end Eosphorus.RequestOrigin

namespace Eosphorus.EvidenceAlternatives

/-- A supplied route must be nonempty and all its passages must be seen. -/
def complete (seen route : List Nat) : Bool :=
  !route.isEmpty && route.all seen.contains

def supported (seen : List Nat) (routes : List (List Nat)) : Bool :=
  routes.any (complete seen)

def designated : List Nat := [0]
def routes : List (List Nat) := [[0, 1], [2, 3]]
def a : List Nat := [0, 4]
def b : List Nat := [2, 3]
def hitCount (seen : List Nat) (targets : List Nat) : Nat :=
  (targets.eraseDups.filter seen.contains).length

theorem equal_visits : a.length = b.length := rfl

theorem designated_rank_reversed :
    hitCount b designated < hitCount a designated ∧
    supported a routes = false ∧ supported b routes = true := by decide

theorem incomplete_route : supported [0, 3] routes = false := by decide

theorem multiple_routes_one_criterion : supported [0,1,2,3] routes = true := by decide

theorem no_alternative (seen : List Nat) : supported seen [] = false := rfl

theorem empty_route_is_not_evidence (seen : List Nat) : complete seen [] = false := rfl

theorem no_visits (routes : List (List Nat)) : supported [] routes = false := by
  induction routes with
  | nil => rfl
  | cons head tail ih =>
    cases head with
    | nil => simpa [supported, complete] using ih
    | cons h t => simpa [supported, complete] using ih

#print axioms equal_visits
#print axioms designated_rank_reversed
#print axioms incomplete_route
#print axioms multiple_routes_one_criterion
#print axioms no_alternative
#print axioms empty_route_is_not_evidence
#print axioms no_visits
end Eosphorus.EvidenceAlternatives

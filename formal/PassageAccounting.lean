namespace Eosphorus.PassageAccounting

/-- Each visit is charged its supplied unit length. -/
def cost (visits : List Nat) : Nat := visits.sum

theorem same_count_not_same_cost :
    ([2] : List Nat).length = ([9] : List Nat).length ∧
    cost [2] ≠ cost [9] := by decide

theorem repeated_visit_cost (n : Nat) : cost [n, n] = n + n := by
  simp [cost]

/-- These are designated content atoms, not propositions checked for truth. -/
def contents (packets : List (List Nat)) : List Nat := packets.flatten

def passageHits (packets : List (List Nat)) : Nat := packets.length

def aCoarse : List (List Nat) := [[0, 1, 2]]
def aFine : List (List Nat) := [[0], [1], [2]]
def bCoarse : List (List Nat) := [[3, 4, 5]]
def bFine : List (List Nat) := [[3], [4], [5]]

theorem same_content :
    contents aCoarse = contents aFine ∧
    contents bCoarse = contents bFine := by decide

/-- Two segmentations of identical respective exposures reverse the hit ranking. -/
theorem partition_reverses_ranking :
    passageHits aCoarse < passageHits bFine ∧
    passageHits bCoarse < passageHits aFine := by decide

theorem equal_content_budget :
    (contents aCoarse).length = (contents bFine).length ∧
    (contents aFine).length = (contents bCoarse).length := by decide

#print axioms same_count_not_same_cost
#print axioms repeated_visit_cost
#print axioms same_content
#print axioms partition_reverses_ranking
#print axioms equal_content_budget

end Eosphorus.PassageAccounting

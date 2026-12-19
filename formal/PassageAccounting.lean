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

/-- Physical page coordinates, one-based; zero and absent pages are unresolved. -/
def originalPage (pageMap : List Nat) (localPage : Nat) : Option Nat :=
  if localPage == 0 then none else pageMap[localPage - 1]?

/-- Coverage under a supplied map, not an authentication of that map. -/
def covered (pageMap visits : List Nat) (page : Nat) : Bool :=
  visits.any (fun i => originalPage pageMap i == some page)

theorem same_local_review_different_original :
    covered [2, 8] [2] 8 = true ∧ covered [3, 9] [2] 8 = false := by decide

theorem no_visit_no_coverage (pageMap : List Nat) (page : Nat) :
    covered pageMap [] page = false := rfl

theorem outside_extract_unresolved :
    originalPage [2, 8] 0 = none ∧ originalPage [2, 8] 3 = none := by decide

theorem repeat_visit_same_coverage (pageMap visits : List Nat) (i page : Nat)
    : covered pageMap (i :: i :: visits) page =
      covered pageMap (i :: visits) page := by
  simp only [covered, List.any_cons]
  cases h : (originalPage pageMap i == some page) <;> simp [h]

#print axioms same_local_review_different_original
#print axioms no_visit_no_coverage
#print axioms outside_extract_unresolved
#print axioms repeat_visit_same_coverage

#print axioms same_count_not_same_cost
#print axioms repeated_visit_cost
#print axioms same_content
#print axioms partition_reverses_ranking
#print axioms equal_content_budget

end Eosphorus.PassageAccounting

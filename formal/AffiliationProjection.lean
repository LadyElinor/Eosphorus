namespace Eosphorus.AffiliationProjection

structure Group where
  id : Nat
  members : List Nat
deriving DecidableEq, Repr

def supports (g : Group) (a b : Nat) : Bool :=
  a != b && g.members.contains a && g.members.contains b

def weight (groups : List Group) (a b : Nat) : Nat :=
  (groups.filter (fun g => supports g a b)).length

def triple (groups : List Group) (a b c : Nat) : Bool :=
  groups.any (fun g => g.members.contains a && g.members.contains b &&
    g.members.contains c)

def retain (groups : List Group) (removed : List Nat) : List Group :=
  groups.filter (fun g => !removed.contains g.id)

def joint : List Group := [⟨1, [0,1,2]⟩]
def separate : List Group := [⟨1,[0,1]⟩, ⟨2,[0,2]⟩, ⟨3,[1,2]⟩]

/-- On the entire three-member universe, even pair multiplicities agree. -/
theorem equal_weighted_projection :
    ∀ a b : Fin 3, weight joint a.val b.val = weight separate a.val b.val := by
  decide

/-- The same pair counts permit opposite answers about a common affiliation. -/
theorem common_group_not_determined :
    triple joint 0 1 2 = true ∧ triple separate 0 1 2 = false := by decide

/-- Removal of one group gives different outcomes despite the equal projection. -/
theorem withdrawal_distinguishes :
    weight (retain joint [1]) 0 2 = 0 ∧
    weight (retain separate [1]) 0 2 = 1 := by decide

/-- If a supporting group survives, it still appears in the retained list. -/
theorem surviving_support {groups : List Group} {removed : List Nat}
    {g : Group} (hg : g ∈ groups) (hr : removed.contains g.id = false) :
    g ∈ retain groups removed := by
  apply List.mem_filter.mpr
  exact ⟨hg, by rw [hr]; rfl⟩

/-- Membership of a retained support is also membership of the original list. -/
theorem retained_support_was_present {groups : List Group} {removed : List Nat}
    {g : Group} (hg : g ∈ retain groups removed) : g ∈ groups := by
  exact (List.mem_filter.mp hg).1

#print axioms equal_weighted_projection
#print axioms common_group_not_determined
#print axioms withdrawal_distinguishes
#print axioms surviving_support
#print axioms retained_support_was_present
end Eosphorus.AffiliationProjection

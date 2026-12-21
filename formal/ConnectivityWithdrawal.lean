namespace Eosphorus.ConnectivityWithdrawal

/-- A path through supplied directed arcs. An undirected graph is the
    special case in which the arc relation is symmetric. -/
inductive Reach (edge : α → α → Prop) (root : α) : α → Prop where
  | base : Reach edge root root
  | step {a b : α} : Reach edge root a → edge a b → Reach edge root b

theorem withdrawal_cannot_create_path {old new : α → α → Prop}
    (subset : ∀ a b, new a b → old a b) {root target : α}
    (path : Reach new root target) : Reach old root target := by
  induction path with
  | base => exact .base
  | step _ h ih => exact .step ih (subset _ _ h)

theorem lost_path_not_recovered_by_deletion {old new : α → α → Prop}
    (subset : ∀ a b, new a b → old a b) {root target : α}
    (absent : ¬ Reach old root target) : ¬ Reach new root target :=
  fun p => absent (withdrawal_cannot_create_path subset p)

/-- Already computed component labels. Their correspondence with the
    graph is a premise, not a verified graph algorithm here. -/
def componentSize (roster : List Nat) (label : Nat → Nat) (root : Nat) : Nat :=
  (roster.filter (fun n => label n == label root)).length

def beforeRoster : List Nat := [0, 1, 2, 3]
def afterRoster : List Nat := [0, 1]
def beforeLabel (n : Nat) : Nat := if n < 3 then 0 else 3
def afterLabel (n : Nat) : Nat := if n < 2 then 0 else n

theorem before_size : componentSize beforeRoster beforeLabel 0 = 3 := by decide
theorem after_size : componentSize afterRoster afterLabel 0 = 2 := by decide

/-- Cross multiplication: the after component is smaller but its share
    of the smaller survivor roster is larger. -/
theorem survivor_share_can_rise :
    componentSize afterRoster afterLabel 0 < componentSize beforeRoster beforeLabel 0 ∧
    componentSize beforeRoster beforeLabel 0 * afterRoster.length <
      componentSize afterRoster afterLabel 0 * beforeRoster.length := by decide

theorem fixed_denominator_does_not_rise (a b n : Nat) (h : a ≤ b) :
    a * n ≤ b * n := Nat.mul_le_mul_right n h

theorem example_fixed_denominator_falls :
    componentSize afterRoster afterLabel 0 * beforeRoster.length <
      componentSize beforeRoster beforeLabel 0 * beforeRoster.length := by decide

#print axioms withdrawal_cannot_create_path
#print axioms lost_path_not_recovered_by_deletion
#print axioms before_size
#print axioms after_size
#print axioms survivor_share_can_rise
#print axioms fixed_denominator_does_not_rise
#print axioms example_fixed_denominator_falls

end Eosphorus.ConnectivityWithdrawal

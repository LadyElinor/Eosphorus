namespace Eosphorus.DependencyClosure

/-- Finite paths in an explicitly stipulated mandatory dependency relation.
A length-zero path requires the root itself. -/
inductive Reachable (requires : α → α → Prop) (root : α) : α → Prop where
  | base : Reachable requires root root
  | step {a b : α} : Reachable requires root a → requires a b → Reachable requires root b

/-- Readiness can include current declaration and independent receipt.
Neither actual graph completeness nor temporal feasibility is asserted. -/
def Complete (requires : α → α → Prop) (ready : α → Prop) (root : α) : Prop :=
  ∀ node, Reachable requires root node → ready node

theorem complete_root {requires : α → α → Prop} {ready : α → Prop} {root : α}
    (h : Complete requires ready root) : ready root :=
  h root .base

theorem complete_direct {requires : α → α → Prop} {ready : α → Prop} {root child : α}
    (h : Complete requires ready root) (edge : requires root child) : ready child :=
  h child (.step .base edge)

theorem complete_two_hop {requires : α → α → Prop} {ready : α → Prop} {root child grandchild : α}
    (h : Complete requires ready root) (e₁ : requires root child)
    (e₂ : requires child grandchild) : ready grandchild :=
  h grandchild (.step (.step .base e₁) e₂)

theorem complete_of_closed_ready {requires : α → α → Prop} {ready : α → Prop} {root : α}
    (hr : ready root) (closed : ∀ a b, ready a → requires a b → ready b) :
    Complete requires ready root := by
  intro node path
  induction path with
  | base => exact hr
  | step _ edge ih => exact closed _ _ ih edge

theorem complete_monotone {requires : α → α → Prop} {ready stronger : α → Prop} {root : α}
    (h : Complete requires ready root) (imp : ∀ x, ready x → stronger x) :
    Complete requires stronger root :=
  fun node path => imp node (h node path)

def chain (a b : Nat) : Prop := (a = 0 ∧ b = 1) ∨ (a = 1 ∧ b = 2)
def ready (n : Nat) : Prop := n ≠ 2

theorem direct_counterexample :
    ready 0 ∧ (∀ n, chain 0 n → ready n) ∧ ¬ Complete chain ready 0 := by
  refine ⟨by unfold ready; decide, ?_, ?_⟩
  · intro n edge
    rcases edge with ⟨_, hn⟩ | ⟨h, _⟩
    · subst n
      unfold ready
      decide
    · contradiction
  · intro h
    have e₁ : chain 0 1 := Or.inl ⟨rfl, rfl⟩
    have e₂ : chain 1 2 := Or.inr ⟨rfl, rfl⟩
    exact (complete_two_hop h e₁ e₂) rfl

#print axioms complete_root
#print axioms complete_direct
#print axioms complete_two_hop
#print axioms complete_of_closed_ready
#print axioms complete_monotone
#print axioms direct_counterexample

end Eosphorus.DependencyClosure

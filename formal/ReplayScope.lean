import Std

namespace Eosphorus.ReplayScope

structure Field where
  name : Nat
  value : Nat
  availableAt : Option Nat
  deriving DecidableEq, Repr

def Available (t : Nat) (f : Field) : Prop :=
  ∃ a, f.availableAt = some a ∧ a ≤ t

def visible (t : Nat) (f : Field) : Bool :=
  match f.availableAt with
  | none => false
  | some a => a ≤ t

def release (t : Nat) (fs : List Field) : List Field :=
  fs.filter (visible t)

def packet (recordAt t : Nat) (fs : List Field) : List Field :=
  if recordAt ≤ t then release t fs else []

def outerOnly (recordAt t : Nat) (fs : List Field) : List Field :=
  if recordAt ≤ t then fs else []

theorem visible_available (t : Nat) (f : Field) (h : visible t f = true) :
    Available t f := by
  unfold visible at h
  split at h
  · contradiction
  · rename_i a ha
    exact ⟨a, ha, of_decide_eq_true h⟩

theorem released_available (t : Nat) (fs : List Field) (f : Field)
    (h : f ∈ release t fs) : Available t f := by
  exact visible_available t f (List.mem_filter.mp h).2

theorem packet_available (r t : Nat) (fs : List Field) (f : Field)
    (h : f ∈ packet r t fs) : Available t f := by
  unfold packet at h
  split at h
  · exact released_available t fs f h
  · simp at h

theorem record_gate (r t : Nat) (fs : List Field) (h : t < r) :
    packet r t fs = [] := by
  simp [packet, Nat.not_le.mpr h]

theorem outer_gate_not_enough :
    ∃ f : Field, f ∈ outerOnly 1 1 [f] ∧ ¬ Available 1 f := by
  refine ⟨⟨1, 5, some 3⟩, by decide, ?_⟩
  simp [Available]

theorem later_singleton_withheld (f : Field) (r t a : Nat)
    (h : f.availableAt = some a) (late : t < a) :
    packet r t [f] = [] := by
  simp [packet, release, visible, h, Nat.not_le.mpr late]

#print axioms visible_available
#print axioms released_available
#print axioms packet_available
#print axioms record_gate
#print axioms outer_gate_not_enough
#print axioms later_singleton_withheld

end Eosphorus.ReplayScope

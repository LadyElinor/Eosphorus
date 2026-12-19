namespace Eosphorus.InquiryCoverage

/-- An annotation supplied for a particular question; not a truth predicate. -/
inductive Annotation where
  | other | contrary | unknown
  deriving DecidableEq, Repr

inductive Role where
  | source | challenge | affected
  deriving DecidableEq, Repr

/-- A finite packet with its reviewed prefix. The unread suffix is not exposed. -/
def observed (packet : List Annotation) (n : Nat) : List Annotation :=
  packet.take n

def negative (packet : List Annotation) (n : Nat) : Prop :=
  packet.length ≤ n ∧ ∀ a ∈ observed packet n, a = .other

theorem negative_requires_complete (packet : List Annotation) (n : Nat)
    (h : negative packet n) : packet.length ≤ n := h.1

theorem negative_excludes_contrary (packet : List Annotation) (n : Nat)
    (h : negative packet n) :
    Annotation.contrary ∉ observed packet n := by
  intro hm
  have bad := h.2 .contrary hm
  contradiction

theorem unknown_blocks_negative (packet : List Annotation) (n : Nat)
    (h : Annotation.unknown ∈ observed packet n) : ¬ negative packet n := by
  intro hn
  have bad := hn.2 .unknown h
  contradiction

theorem empty_observation_not_empty_packet :
    observed [.contrary] 0 = [] ∧ ¬ negative [.contrary] 0 := by
  constructor
  · rfl
  · intro h
    have impossible := h.1
    simp at impossible

theorem same_observation_different_contrary :
    observed [.other, .other] 1 = observed [.other, .contrary] 1 ∧
    Annotation.contrary ∉ ([.other, .other] : List Annotation) ∧
    Annotation.contrary ∈ ([.other, .contrary] : List Annotation) := by decide

/-- A challenge-labelled return of non-contrary material is possible. -/
def returned : Role × Annotation := (.challenge, .other)

theorem label_not_contrary :
    returned.1 = .challenge ∧ returned.2 ≠ .contrary := by decide

#print axioms negative_requires_complete
#print axioms negative_excludes_contrary
#print axioms unknown_blocks_negative
#print axioms empty_observation_not_empty_packet
#print axioms same_observation_different_contrary
#print axioms label_not_contrary

end Eosphorus.InquiryCoverage

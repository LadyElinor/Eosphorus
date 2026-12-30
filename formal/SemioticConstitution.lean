import Caption
set_option autoImplicit false

namespace SemioticConstitution

/-- An observation settles a question only when the answer is constant
    on every set of situations yielding the same observation. -/
def Settles {W A : Type} (observe : W → A) (question : W → Prop) : Prop :=
  ∀ x y, observe x = observe y → (question x ↔ question y)

theorem counterexample {W A : Type} {s : W → A} {q : W → Prop}
    (x y : W) (same : s x = s y) (yes : q x) (no : ¬ q y) : ¬ Settles s q :=
  fun h => no ((h x y same).mp yes)

theorem recoding {W A B : Type} {s : W → A} {q : W → Prop}
    (f : A → B) (h : ¬ Settles s q) : ¬ Settles (f ∘ s) q :=
  fun g => h (fun x y eq => g x y (congrArg f eq))

/-- Synthetic crossing. The printed name can be identical for two people.
    Width is in a common unit. There is no claim about real accessibility. -/
structure Crossing where
  printedName : Nat
  person : Nat
  plankPresent : Bool
  width : Nat
  needed : Nat
  price : Nat
  lostHours : Nat
  eventualTrips : Nat
  onTime : Bool

def fits (w : Crossing) : Prop := w.plankPresent = true ∧ w.needed ≤ w.width

def a : Crossing := ⟨9,1,true,50,40,5,0,1,true⟩
def b : Crossing := ⟨9,2,true,50,80,5,2,1,false⟩

theorem name_limit : ¬ Settles Crossing.printedName (fun w => w.person = 1) :=
  counterexample a b rfl rfl (by decide)

theorem description_limit : ¬ Settles Crossing.plankPresent fits :=
  counterexample a b rfl (by unfold fits; decide) (by unfold fits; decide)

theorem price_limit : ¬ Settles Crossing.price (fun w => w.lostHours = 0) :=
  counterexample a b rfl rfl (by decide)

theorem measure_limit : ¬ Settles Crossing.eventualTrips (fun w => w.onTime = true) :=
  counterexample a b rfl rfl (by decide)

theorem joint_limit : ¬ Settles
    (fun w : Crossing => (w.printedName, w.plankPresent, w.price, w.eventualTrips)) fits :=
  counterexample a b rfl (by unfold fits; decide) (by unfold fits; decide)

theorem width_check : Settles
    (fun w : Crossing => (w.plankPresent, w.width, w.needed)) fits := by
  intro x y h
  simp only [Prod.mk.injEq] at h
  simp [fits, h.1, h.2.1, h.2.2]

/-- A valid conditional can hold even though its premise fails. -/
theorem premise_limit : ¬ (∀ P Q : Prop, (P → Q) → P) :=
  fun h => h False True (fun _ => True.intro)

theorem reprint_limit (xs : List Caption.Entry) (e : Caption.Entry)
    (h : e ∈ xs) (q : Caption.Claim) (o : Nat)
    (missing : ¬ Caption.supports xs q o) : ¬ Caption.supports (e :: xs) q o :=
  fun seen => missing ((Caption.copy_preserves_origins xs e h q o).mp seen)

#print axioms recoding
#print axioms joint_limit
#print axioms width_check
#print axioms premise_limit
#print axioms reprint_limit
end SemioticConstitution

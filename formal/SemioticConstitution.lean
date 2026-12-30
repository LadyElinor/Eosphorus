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

/-- VIII–X. Hold the report fixed while varying one fact outside it.
    These are possible histories, not findings about a particular person. -/
structure History where
  wants : Bool
  uses : Nat
  freeFormation : Bool
  needSurvivesRestoration : Bool
  canRevise : Bool

def report (h : History) := (h.wants, h.uses)

theorem expression_limit :
    ¬ Settles report (fun h => h.freeFormation = true) :=
  counterexample ⟨true, 1000, true, true, true⟩
    ⟨true, 1000, false, true, true⟩ rfl rfl (by decide)

theorem dependence_limit :
    ¬ Settles report (fun h => h.needSurvivesRestoration = true) :=
  counterexample ⟨true, 1000, true, true, true⟩
    ⟨true, 1000, true, false, true⟩ rfl rfl (by decide)

theorem opportunity_limit :
    ¬ Settles report (fun h => h.canRevise = true) :=
  counterexample ⟨true, 1000, true, true, true⟩
    ⟨true, 1000, true, true, false⟩ rfl rfl (by decide)

theorem score_limit {A : Type} (score : Bool × Nat → A) :
    ¬ Settles (score ∘ report) (fun h => h.needSurvivesRestoration = true) :=
  recoding score dependence_limit

theorem expression_observed : Settles report (fun h => h.wants = true) := by
  intro x y eq
  have same : x.wants = y.wants := congrArg Prod.fst eq
  change x.wants = true ↔ y.wants = true
  rw [same]

#print axioms expression_limit
#print axioms dependence_limit
#print axioms opportunity_limit
#print axioms score_limit
#print axioms expression_observed

/-- Article XI. All times are minutes from a common origin. -/
def onTime (bell arrival : Nat) : Bool := decide (arrival ≤ bell)

theorem punctuality_limit {A : Type} (score : Bool → A) :
    ¬ Settles (score ∘ onTime 510) (fun t => t ≤ 480) :=
  recoding score (counterexample 480 490 rfl (by decide) (by decide))

theorem flag_fits_iff (bell deadline : Nat) :
    Settles (onTime bell) (fun t => t ≤ deadline) ↔ bell = deadline := by
  constructor
  · intro h
    by_cases earlier : bell < deadline
    · have eq : onTime bell deadline = onTime bell (deadline + 1) := by
        simp [onTime, Nat.not_le.mpr earlier, show ¬ deadline + 1 ≤ bell by omega]
      have bad := (h _ _ eq).mp (Nat.le_refl deadline)
      omega
    · have eq : onTime bell deadline = onTime bell bell := by
        simp [onTime, show deadline ≤ bell by omega]
      have bound := (h _ _ eq).mp (Nat.le_refl deadline)
      omega
  · rintro rfl x y eq
    exact iff_of_eq (by simpa [onTime] using eq)

theorem raw_time_suffices (deadline : Nat) :
    Settles (fun t : Nat => t) (fun t => t ≤ deadline) := by
  intro x y eq
  change x = y at eq
  rw [eq]

#print axioms punctuality_limit
#print axioms flag_fits_iff
#print axioms raw_time_suffices
end SemioticConstitution

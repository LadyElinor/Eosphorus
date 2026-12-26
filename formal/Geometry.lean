import Std

namespace Geometry

-- I. A possible record need not exhaust a life.
structure Life where
  pain : Bool
  report : Bool
  power : Nat

theorem I1 : ∃ a b : Life, a.report = false ∧ b.report = false ∧
    a.pain = true ∧ b.pain = false :=
  ⟨⟨true,false,0⟩, ⟨false,false,0⟩, rfl, rfl, rfl, rfl⟩

-- The equality premise represents a moral commitment about otherwise like cases.
theorem I2 (weight : Life → Nat)
    (parity : ∀ a b : Life, a.pain = b.pain → weight a = weight b)
    (x y : Life) (same : x.pain = y.pain) :
    ¬ (x.power > y.power ∧ weight x > weight y) := by
  have h := parity x y same
  intro pair
  have more := pair.2
  omega

-- II. Correct on every possible life.
def SoundRead (f : Bool → Bool) := ∀ a : Life, f a.report = a.pain

theorem II1 (f : Bool → Bool) : ¬ SoundRead f := by
  obtain ⟨a,b,ha,hb,hp,hq⟩ := I1
  intro h
  have u := h a
  have v := h b
  rw [ha,hp] at u
  rw [hb,hq] at v
  exact Bool.noConfusion (u.symm.trans v)

theorem II2 {α : Type} (copy : Bool → α) (readout : α → Bool) :
    ¬ SoundRead (readout ∘ copy) := II1 _

-- III. Speak only when expected relief strictly exceeds the private cost.
def speaks (relief cost : Nat) := relief > cost

theorem III1 {r c d : Nat} (quiet : ¬ speaks r c) (rise : c ≤ d) :
    ¬ speaks r d := by
  unfold speaks at *
  omega

theorem III2 {r c d : Nat} (low : c < r) (high : r ≤ d) :
    speaks r c ∧ ¬ speaks r d := by
  unfold speaks
  omega

-- IV. A single refusal route, resources before imposed loss.
def free (permit : Prop) (stock loss floor : Nat) :=
  permit ∧ floor + loss ≤ stock

theorem IV1 (s l f : Nat) (shortfall : s < f + l) : ¬ free True s l f := by
  intro h
  exact (Nat.not_le_of_lt shortfall) h.2

theorem IV2 {p : Prop} {s l f : Nat} (permission : p) (base : f ≤ s)
    (blocked : ¬ free p s l f) :
    free p s 0 f ∧ ¬ free p s l f :=
  ⟨⟨permission,base⟩,blocked⟩

-- V. One proposed use, authority for a specific purpose.
def useOK (grantFor task : Nat) (live : Prop) := live ∧ grantFor = task
def joint (g t : Nat) (live yes permit : Prop) (s l f : Nat) :=
  useOK g t live ∧ yes ∧ free permit s l f

theorem V1 {g t s l f : Nat} {a y p : Prop} (other : g ≠ t) :
    ¬ joint g t a y p s l f := fun h => other h.1.2

theorem V2 {g t s l f : Nat} {a y p : Prop} (valid : useOK g t a)
    (yes : y) (permit : p) (base : f ≤ s) (shortfall : s < f + l) :
    ¬ joint g t a y p s l f ∧ joint g t a y p s 0 f := by
  have bad : ¬ free p s l f := fun h => IV1 s l f shortfall ⟨trivial,h.2⟩
  exact ⟨fun h => bad h.2.2,valid,yes,(IV2 permit base bad).1⟩

-- VI. One valid claim, paid if and only if pressed.
def gain (r c d payment overhead penalty : Nat) :=
  speaks r c ∧ ¬ speaks r d ∧ overhead + penalty < payment

theorem VI1 {r c d m k z : Nat} (low : c < r) (high : r ≤ d)
    (saving : k + z < m) : gain r c d m k z :=
  ⟨(III2 low high).1,(III2 low high).2,saving⟩

theorem VI2 {r c d m k z : Nat} (h : gain r c d m k z) :
    ¬ gain r c d m k (z + (m - (k + z))) ∧ ¬ speaks r d := by
  refine ⟨?_,h.2.1⟩
  intro g
  have e := g.2.2
  omega

-- VII. One room, two possible hours, two people.
def fits (A B : Bool → Prop) :=
  ∃ i j, A i ∧ B j ∧ i ≠ j

theorem VII1 (t : Bool) :
    (∃ i, i = t) ∧ (∃ j, j = t) ∧ ¬ fits (· = t) (· = t) := by
  refine ⟨⟨t,rfl⟩,⟨t,rfl⟩,?_⟩
  rintro ⟨i,j,hi,hj,hne⟩
  exact hne (hi.trans hj.symm)

theorem VII2 {A B C D : Bool → Prop} (h : fits A B)
    (ac : ∀ i, A i → C i) (bd : ∀ j, B j → D j) : fits C D := by
  obtain ⟨i,j,hi,hj,ne⟩ := h
  exact ⟨i,j,ac i hi,bd j hj,ne⟩

-- VIII. A transfer request. The incumbent stays responsible until confirmed.
def owner (old next : Nat) (accept ready : Bool) :=
  if accept && ready then next else old

theorem VIII1 (old next : Nat) (a b : Bool) (gap : a = false ∨ b = false) :
    owner old next a b = old := by
  rcases gap with h | h <;> simp [owner,h]

theorem VIII2 (old next g t : Nat) (live : Prop) (other : g ≠ t) :
    owner old next true true = next ∧ ¬ useOK g t live :=
  ⟨rfl,fun h => other h.2⟩

-- IX. Costs measured in non-overlapping minutes.
def leisure (day work care review reserve : Nat) :=
  work + care + review + reserve ≤ day

theorem IX1 {day w c r q : Nat} (h : leisure day w c r q) :
    free True day (w+c+r) q ∧ leisure day w c 0 (q+r) := by
  unfold leisure at h
  refine ⟨⟨trivial,?_⟩,?_⟩
  · omega
  · unfold leisure
    omega

theorem IX2 {day w c r q : Nat} {A B : Bool → Prop}
    (h : leisure day w c r q) (slots : fits A B) (yes : Prop) :
    (yes ∧ fits A B ∧ leisure day w c 0 (q+r)) ↔ yes :=
  ⟨fun j => j.1,fun y => ⟨y,slots,(IX1 h).2⟩⟩

#print axioms I1
#print axioms I2
#print axioms II1
#print axioms II2
#print axioms III1
#print axioms III2
#print axioms IV1
#print axioms IV2
#print axioms V1
#print axioms V2
#print axioms VI1
#print axioms VI2
#print axioms VII1
#print axioms VII2
#print axioms VIII1
#print axioms VIII2
#print axioms IX1
#print axioms IX2
end Geometry

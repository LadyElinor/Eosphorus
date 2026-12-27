import Geometry

namespace Second
open Geometry

-- I. Same two people, same baseline and budget choice.
def total (x : Nat × Nat) := x.1 + x.2
def least (x : Nat × Nat) := min x.1 x.2

theorem I3 (a b k : Nat) (gap : a + 1 < b) (large : 1 < k) :
    total (a+1,b) < total (a,b+k) ∧ least (a,b+k) < least (a+1,b) := by
  unfold total least
  dsimp
  omega

theorem I4 (a b d : Nat) (small : a+d ≤ b) (pos : 0 < d) :
    total (a+d,b) = total (a,b+d) ∧ least (a,b+d) < least (a+d,b) := by
  unfold total least
  dsimp
  omega

-- II. Counts among silent (p,q) and reporting (r,s) residents.
theorem II3 (p q r s : Nat) :
    p * (p+q+r+s) < (p+r) * (p+q) ↔ p*s < r*q := by
  simp only [Nat.mul_add, Nat.add_mul]
  rw [Nat.mul_comm r p]
  omega

theorem II4 (p q r s : Nat) :
    p * (p+q+r+s) = (p+r) * (p+q) ↔ p*s = r*q := by
  simp only [Nat.mul_add, Nat.add_mul]
  rw [Nat.mul_comm r p]
  omega

-- III. Two rounds. Compare a costly first report with silence in both rounds.
def worth (r c future penalty : Nat) := c + penalty < r + future

theorem III3 (r c f k : Nat) (today : c < r) (loss : r+f ≤ c+k) :
    speaks r c ∧ ¬ worth r c f k := by
  unfold speaks worth
  omega

theorem III4 {r c f k : Nat} (quiet : ¬ worth r c f k) (pay : c < r) :
    r + f - c ≤ k ∧ worth r c f (r + f - c - 1) := by
  unfold worth at *
  omega

-- IV. Stock in two nonfungible goods. Arbitrarily large cash cannot buy a missing hour.
def both (s t l h f g : Nat) := free True s l f ∧ free True t h g

theorem IV3 (s t l h f g : Nat) (gap : t < g+h) :
    ¬ both s t l h f g := fun z => IV1 t h g gap z.2

theorem IV4 (s t l h f g : Nat) :
    both (s + (f+l-s)) (t + (g+h-t)) l h f g ∧
    ∀ x y, both (s+x) (t+y) l h f g → f+l-s ≤ x ∧ g+h-t ≤ y := by
  simp only [both, free, true_and]
  constructor
  · omega
  · intro x y z
    omega

-- V. Distinct roles, half-open warrant intervals and parent revocation.
def active (start stop revoke now : Nat) :=
  start ≤ now ∧ now < stop ∧ now < revoke
def delegated (g u t a b r x y z n : Nat) :=
  useOK g u (active a b r n) ∧ useOK u t (active x y z n)

theorem V3 {g u t a b r x y z n : Nat} (ok : delegated g u t a b r x y z n) :
    g = t ∧ max a x ≤ n ∧ n < min (min b r) (min y z) := by
  obtain ⟨⟨⟨_,_,_⟩,e⟩,⟨⟨_,_,_⟩,d⟩⟩ := ok
  exact ⟨e.trans d,by omega,by omega⟩

theorem V4 {g u t a b r x y z n : Nat} (cut : r ≤ n) :
    ¬ delegated g u t a b r x y z n := by
  intro ok
  have h := (V3 ok).2.2
  omega

-- VI. Compare baseline with a severe procedure. Payment can be positive yet too small to induce pursuit.
theorem VI3 {r c d m k z : Nat} (low : c < r) (high : r ≤ d)
    (profitable : k + z < m) :
    gain r c d m k z ∧ ¬ gain r c d m k (z + (m-(k+z))) ∧ ¬ speaks r d :=
  ⟨VI1 low high profitable, VI2 (VI1 low high profitable)⟩

theorem VI4 {r c d m k z : Nat} (h : gain r c d m k z) (x y : Nat) :
    (¬ gain r c d m k (z+x) ∧ speaks r (d-y)) ↔
      m-(k+z) ≤ x ∧ d-r+1 ≤ y := by
  unfold gain speaks at *
  omega

-- VII. Assignment encoded by Mara's hour. Tomas receives its complement.
def works {α : Type} (signal : Bool → α) (choose : α → Bool) :=
  ∀ w, choose (signal w) = w

theorem VII3 {α : Type} (signal : Bool → α) :
    (∃ choose, works signal choose) ↔ signal false ≠ signal true := by
  constructor
  · rintro ⟨choose,h⟩ eq
    have a := h false
    rw [eq, h true] at a
    cases a
  · intro distinct
    classical
    refine ⟨fun x => if x = signal false then false else true, ?_⟩
    intro w
    cases w <;> simp [Ne.symm distinct]

theorem VII4 {Person Slot : Type} (allowed : Person → Slot → Prop)
    (pick : Person → Slot) (usable : ∀ p, allowed p (pick p))
    (unique : ∀ p q, pick p = pick q → p = q)
    (i j : Person) (distinct : i ≠ j)
    (forced : ∀ t, allowed i t → t = pick j) : False := by
  exact distinct (unique i j (forced _ (usable i)))

-- VIII. A reserve starts at t and must finish two jobs by d on a single desk.
def cover (t x y d : Nat) := t+x+y ≤ d

theorem VIII3 (t x y d : Nat) (one : t+x ≤ d) (two : t+y ≤ d)
    (short : d < t+x+y) :
    ¬ cover t x y d ∧ cover t (max x y) 0 d := by
  unfold cover
  omega

theorem VIII4 (t x y d : Nat) :
    cover t x y (d+(t+x+y-d)) ∧
    ∀ e, cover t x y (d+e) → t+x+y-d ≤ e := by
  unfold cover
  constructor
  · omega
  · intro e h
    omega

-- IX. An uninterrupted interval cannot be assembled from fragments.
def blockFits (left right q : Nat) := q ≤ left ∨ q ≤ right

theorem IX3 (l r q : Nat) (small : l < q) (short : r < q) (sum : q ≤ l+r) :
    leisure (l+r) 0 0 0 q ∧ ¬ blockFits l r q := by
  unfold leisure blockFits
  omega

theorem IX4 (l r q : Nat) (short : max l r < q) (sum : q ≤ l+r) :
    let move := q - max l r
    move ≤ min l r ∧ max l r + move = q ∧
    ∀ k, max l r + k ≥ q → move ≤ k := by
  dsimp
  constructor
  · omega
  constructor
  · omega
  intro k h
  omega

-- X. A private reason is an arbitrary label. Only the selected hour may be disclosed.
def plan {α : Type} (s : Bool → α) (t x y d l r q : Nat) :=
  ∃ f, works s f ∧ cover t x y d ∧ blockFits l r q

theorem X1 {α : Type} (s : Bool → α) (t x y d l r q : Nat) :
    plan s t x y d l r q ↔
      s false ≠ s true ∧ t+x+y ≤ d ∧ q ≤ max l r := by
  constructor
  · rintro ⟨f,h,hc,hb⟩
    unfold blockFits at hb
    exact ⟨(VII3 s).mp ⟨f,h⟩,hc,by omega⟩
  · rintro ⟨sep,hc,hb⟩
    obtain ⟨f,h⟩ := (VII3 s).mpr sep
    exact ⟨f,h,hc,by unfold blockFits; omega⟩

theorem X2 (t x y d l r q : Nat) (short : max l r < q) (sum : q ≤ l+r) :
    let e := t+x+y-d
    let k := q-max l r
    plan id t x y (d+e) (max l r+k) (min l r-k) q ∧
    ∀ a b, b ≤ min l r →
      plan id t x y (d+a) (max l r+b) (min l r-b) q → e ≤ a ∧ k ≤ b := by
  dsimp only
  obtain ⟨_,fill,minimal⟩ := IX4 l r q short sum
  constructor
  · apply (X1 _ _ _ _ _ _ _ _).mpr
    exact ⟨by decide,(VIII4 t x y d).1,by omega⟩
  · intro a b _ p
    obtain ⟨_,hc,hb⟩ := (X1 _ _ _ _ _ _ _ _).mp p
    exact ⟨(VIII4 t x y d).2 a hc,minimal b (by omega)⟩

#print axioms I3
#print axioms I4
#print axioms II3
#print axioms II4
#print axioms III3
#print axioms III4
#print axioms IV3
#print axioms IV4
#print axioms V3
#print axioms V4
#print axioms VI3
#print axioms VI4
#print axioms VII3
#print axioms VII4
#print axioms VIII3
#print axioms VIII4
#print axioms IX3
#print axioms IX4
#print axioms X1
#print axioms X2
-- Only a voluntary report can distinguish these two worlds.
def notice (r d y : Nat) (w : Bool) : Option Bool :=
  if d-y < r then some w else none

theorem X3 {r c d m k z : Nat} (g : gain r c d m k z)
    (fine help t x y due l b q : Nat) :
    (¬ gain r c d m k (z+fine) ∧ plan (notice r d help) t x y due l b q) ↔
    m-(k+z) ≤ fine ∧ d-r+1 ≤ help ∧ t+x+y ≤ due ∧ q ≤ max l b := by
  have channel : notice r d help false ≠ notice r d help true ↔ speaks r (d-help) := by
    by_cases h : d-help < r
    · simp [notice, h, speaks, gt_iff_lt]
    · simp [notice, h, speaks, gt_iff_lt]
  rw [X1, channel, ← and_assoc, VI4 g fine help, and_assoc]

-- Extra work is taken from the longer interval. The shorter cannot supply q.
theorem X4 (t x y due l b q : Nat) (short : b < q) :
    (∃ e, cover t x y (due+e) ∧ blockFits (l-e) b q) ↔
    (t+x+y-due) + q ≤ l := by
  constructor
  · rintro ⟨e,h,u⟩
    have m := (VIII4 t x y due).2 e h
    unfold blockFits at u
    omega
  · intro h
    exact ⟨_, (VIII4 t x y due).1, Or.inl (by omega)⟩

#print axioms X3
#print axioms X4
end Second

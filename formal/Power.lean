import Continuity

/-!
Book III. The Anatomy of Power. Opportunities are relative to the documented
information, mandates and means. No duty or intent is inferred from opportunity.
-/
set_option autoImplicit false
namespace Eosphorus.Power
open Eosphorus.Continuity

/-- One route to the same outcome. The lead needs the named act. Other desks
are indispensable inputs to this route. Resources are snapshots as of each tick. -/
structure Route where
  lead : Nat
  otherDesks : List Nat
  informed : Nat
  duration : Nat
  resources : Nat → Resources

def ready (d : Duty) (r : Route) (t : Nat) : Bool :=
  decide (r.informed ≤ t) &&
    viable { d with service := r.duration } r.lead t (r.resources t)

/-- Search through the inclusive bound. A gap in availability is allowed. -/
def earliest (test : Nat → Bool) : Nat → Option Nat
  | 0 => if test 0 then some 0 else none
  | n + 1 =>
    match earliest test n with
    | some t => some t
    | none => if test (n + 1) then some (n + 1) else none

def First (test : Nat → Bool) (bound : Nat) : Option Nat → Prop
  | none => ∀ t, t ≤ bound → test t = false
  | some t => t ≤ bound ∧ test t = true ∧ ∀ s, s < t → test s = false

/-- Both branches are certified, including absence in the searched interval. -/
theorem first_opportunity (test : Nat → Bool) (bound : Nat) :
    First test bound (earliest test bound) := by
  induction bound with
  | zero =>
    cases h : test 0 <;> simp [earliest, First, h]
  | succ n ih =>
    cases h : earliest test n with
    | some t =>
      rw [h] at ih
      obtain ⟨le, ok, before⟩ := ih
      simp only [earliest, h]
      exact ⟨Nat.le.step le, ok, before⟩
    | none =>
      rw [h] at ih
      cases last : test (n + 1) with
      | true =>
        simp only [earliest, h, last, if_true]
        exact ⟨Nat.le_refl _, last, fun s lt => ih s (by omega)⟩
      | false =>
        simp only [earliest, h, last, Bool.false_eq_true, if_false]
        intro t le
        by_cases eq : t = n + 1
        · exact eq.symm ▸ last
        · exact ih t (by omega)

/-- For a specified route, do not use a date before the office was informed. -/
theorem documented_start (d : Duty) (r : Route) (t : Nat)
    (found : earliest (ready d r) d.work.due = some t) :
    r.informed ≤ t ∧ t + r.duration ≤ d.work.due ∧ ∀ s, s < t → ready d r s = false := by
  have result := first_opportunity (ready d r) d.work.due
  rw [found] at result
  obtain ⟨_, good, before⟩ := result
  simp only [ready, viable, timely, Bool.and_eq_true, decide_eq_true_eq] at good
  exact ⟨good.1, good.2.2.2.2.2, before⟩

/-- From the current tick through the original deadline, is there a usable start? -/
def usable (d : Duty) (now : Nat) (r : Route) : Bool :=
  (List.range (d.work.due + 1)).any fun t => decide (now ≤ t) && ready d r t

theorem usable_iff (d : Duty) (now : Nat) (r : Route) :
    usable d now r = true ↔ ∃ t, t ≤ d.work.due ∧ now ≤ t ∧ ready d r t = true := by
  simp [usable, Nat.lt_succ_iff]

def uses (r : Route) (office : Nat) : Bool :=
  decide (r.lead = office ∨ office ∈ r.otherDesks)

def without (routes : List Route) (office : Nat) : List Route :=
  routes.filter fun r => !(uses r office)

def possible (d : Duty) (now : Nat) (routes : List Route) : Bool :=
  routes.any (usable d now)

/-- Test removal, holding the other routes fixed. No initial possibility means
there is no demonstrated dependency on this office. -/
def indispensable (d : Duty) (now : Nat) (routes : List Route) (office : Nat) : Bool :=
  possible d now routes && !(possible d now (without routes office))

/-- The separate premise of control is supplied, never inferred from centrality. -/
def veto (d : Duty) (now : Nat) (routes : List Route)
    (office : Nat) (canWithhold : Bool) : Bool :=
  canWithhold && indispensable d now routes office

theorem alternative_defeats_necessity (d : Duty) (now : Nat) (routes : List Route)
    (office : Nat) (r : Route) (listed : r ∈ routes) (free : uses r office = false)
    (works : usable d now r = true) :
    indispensable d now routes office = false := by
  have survives : possible d now (without routes office) = true := by
    apply List.any_eq_true.mpr
    exact ⟨r, List.mem_filter.mpr ⟨listed, by simp [free]⟩, works⟩
  simp [indispensable, survives]

theorem effective_veto (d : Duty) (now : Nat) (routes : List Route)
    (office : Nat) (canWithhold : Bool) :
    veto d now routes office canWithhold = true ↔
      canWithhold = true ∧ possible d now routes = true ∧
      ∀ r ∈ routes, usable d now r = true → uses r office = true := by
  constructor
  · intro h
    simp only [veto, Bool.and_eq_true] at h
    obtain ⟨control, needed⟩ := h
    have both := needed
    simp only [indispensable, Bool.and_eq_true] at both
    refine ⟨control, both.1, ?_⟩
    intro r listed good
    cases dep : uses r office with
    | true => rfl
    | false =>
      have no := alternative_defeats_necessity d now routes office r listed dep good
      rw [no] at needed
      contradiction
  · rintro ⟨control, yes, allUse⟩
    have gone : possible d now (without routes office) = false := by
      cases h : possible d now (without routes office) with
      | false => rfl
      | true =>
        obtain ⟨r, mem, good⟩ := List.any_eq_true.mp h
        obtain ⟨listed, bypass⟩ := List.mem_filter.mp mem
        simp [allUse r listed good] at bypass
    simp [veto, indispensable, control, yes, gone]

end Eosphorus.Power

#print axioms Eosphorus.Power.first_opportunity
#print axioms Eosphorus.Power.documented_start
#print axioms Eosphorus.Power.usable_iff
#print axioms Eosphorus.Power.alternative_defeats_necessity
#print axioms Eosphorus.Power.effective_veto

namespace Eosphorus.Power
open Eosphorus.Relations

/-- The extra coordinate is the custodian, not another observation. -/
abbrev Archive := Nat → Ledger

def origins (a : Archive) : Ledger := fun c i side => ∃ k, a k c i side

def duplicate (a : Archive) (source target : Nat) : Archive :=
  fun k c i side => a k c i side ∨ (k = target ∧ a source c i side)

def lose (a : Archive) (k : Nat) : Archive :=
  fun j c i side => j ≠ k ∧ a j c i side

/-- For an item held in one place, a faithful copy changes its survival
after a loss while keeping the entire ledger of origins and sides equal. -/
theorem custody_not_corroboration (a : Archive) (src dst : Nat) (different : dst ≠ src)
    (c : Claim) (i : Nat) (side : Bool) (held : a src c i side)
    (alone : ∀ k, a k c i side → k = src) :
    origins (duplicate a src dst) = origins a ∧
    ¬ origins (lose a src) c i side ∧
    origins (lose (duplicate a src dst) src) c i side := by
  refine ⟨?_, ?_, ⟨dst, different, Or.inr ⟨rfl, held⟩⟩⟩
  · funext q j b
    apply propext
    constructor
    · rintro ⟨k, old | ⟨_, copied⟩⟩
      · exact ⟨k, old⟩
      · exact ⟨src, copied⟩
    · rintro ⟨k, h⟩
      exact ⟨k, Or.inl h⟩
  · rintro ⟨k, ne, h⟩
    exact ne (alone k h)

/-- The index shows exact hits in its declared domain. Outside the domain
a missing hit can describe either world. -/
def index (covered world : Nat → Bool) (x : Nat) : Bool :=
  covered x && world x

theorem incomplete_coverage (covered world : Nat → Bool) (x : Nat)
    (gap : covered x = false) :
    ∃ a b, index covered a = index covered world ∧
      index covered b = index covered world ∧ a x = true ∧ b x = false := by
  have unchanged (v : Bool) :
      index covered (fun y => if y = x then v else world y) = index covered world := by
    funext y
    by_cases same : y = x
    · simp [index, same, gap]
    · simp [index, same]
  exact ⟨_, _, unchanged true, unchanged false, if_pos rfl, if_pos rfl⟩

theorem covered_cell (covered world : Nat → Bool) (x : Nat)
    (included : covered x = true) : index covered world x = world x := by
  simp [index, included]

/-- The claim includes the occasion of the reported event. Arrival is a
different clock. A revision identifies a version of the same proposition. -/
structure Notice where
  claim : Claim
  revision : Nat
  recipient : Nat
  arrived : Nat
  deriving DecidableEq

def asOf (mail : List Notice) (office day : Nat) : List Notice :=
  mail.filter fun n => decide (n.recipient = office ∧ n.arrived ≤ day)

/-- Partial histories are reconstructed by receipt, even when a later
correction concerns an event before the decision. -/
theorem correction_preserves_history (mail updates : List Notice) (office day : Nat)
    (later : ∀ n ∈ updates, n.recipient = office → day < n.arrived) :
    asOf (mail ++ updates) office day = asOf mail office day := by
  induction updates with
  | nil => simp
  | cons n ns ih =>
    have skip : ¬ (n.recipient = office ∧ n.arrived ≤ day) := by
      rintro ⟨dest, le⟩
      exact (Nat.not_lt_of_ge le) (later n (by simp) dest)
    have rest := ih (fun m hm => later m (List.mem_cons_of_mem n hm))
    simp [asOf, List.filter_append, skip] at rest ⊢
    exact rest

/-- Record reliance on a specific version. A review reopens a particular
decision, even when another decision used the same source at the same desk. -/
structure Decision where
  id : Nat
  office : Nat
  day : Nat
  basis : Notice
  deriving DecidableEq

structure Review where
  decision : Decision
  correction : Notice
  day : Nat
  deriving DecidableEq

structure Register where
  mail : List Notice
  decisions : List Decision
  reviews : List Review

def relies (book : Register) (d : Decision) : Bool :=
  decide (d ∈ book.decisions ∧ d.basis ∈ asOf book.mail d.office d.day)

def delivered (book : Register) (d : Decision) (fix : Notice) (now : Nat) : Bool :=
  decide (fix ∈ asOf book.mail d.office now ∧ fix.claim = d.basis.claim ∧
    d.basis.revision < fix.revision ∧ d.day < fix.arrived)

def reconsidered (book : Register) (d : Decision) (fix : Notice) (now : Nat) : Bool :=
  book.reviews.any fun r => decide (r.decision = d ∧ r.correction = fix ∧
    fix.arrived ≤ r.day ∧ r.day ≤ now)

/-- This flags just the gap after delivery. Undelivered corrections need
their own inquiry. Lack of a review entry is not evidence of intent. -/
def pending (book : Register) (d : Decision) (fix : Notice) (now : Nat) : Bool :=
  relies book d && delivered book d fix now && !(reconsidered book d fix now)

/-- Appending a genuine later correction makes a previously unreviewed
dependency visible. Delivery alone cannot discharge this review. -/
theorem downstream_repair (book : Register) (d : Decision) (fix : Notice) (now : Nat)
    (used : relies book d = true)
    (recipient : fix.recipient = d.office) (same : fix.claim = d.basis.claim)
    (newer : d.basis.revision < fix.revision) (afterDecision : d.day < fix.arrived)
    (received : fix.arrived ≤ now) (openReview : reconsidered book d fix now = false) :
    let updated := { book with mail := book.mail ++ [fix] }
    delivered updated d fix now = true ∧ pending updated d fix now = true := by
  let updated := { book with mail := book.mail ++ [fix] }
  have frozen : asOf updated.mail d.office d.day = asOf book.mail d.office d.day := by
    apply correction_preserves_history
    intro n h _
    have eq : n = fix := List.mem_singleton.mp h
    exact eq.symm ▸ afterDecision
  have old : relies updated d = true := by
    simp only [relies, decide_eq_true_eq] at used ⊢
    exact ⟨used.1, by rw [frozen]; exact used.2⟩
  have reached : delivered updated d fix now = true := by
    simp [delivered, updated, asOf, recipient, received, same, newer, afterDecision]
  have still : reconsidered updated d fix now = false := openReview
  refine ⟨reached, ?_⟩
  change pending updated d fix now = true
  simp [pending, old, reached, still]

end Eosphorus.Power

#print axioms Eosphorus.Power.custody_not_corroboration
#print axioms Eosphorus.Power.incomplete_coverage
#print axioms Eosphorus.Power.covered_cell
#print axioms Eosphorus.Power.correction_preserves_history
#print axioms Eosphorus.Power.downstream_repair

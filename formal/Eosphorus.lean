import Std

/-!
Eosphorus, Book I. These results are implications within the definitions below.
The model takes the histories, feasible acts and warrants as inputs. It has
no oracle for the truth of a report, moral worth or legitimate government.
-/
set_option autoImplicit false
namespace Eosphorus

section Inquiry

variable {H R Y A Q : Type}

/-- A record may fail to distinguish histories with different private meanings. -/
theorem no_decoder (record : H → R) (meaning : H → Y) (x y : H)
    (same : record x = record y) (different : meaning x ≠ meaning y) :
    ¬ ∃ read : R → Y, ∀ h, read (record h) = meaning h := by
  rintro ⟨read, correct⟩
  apply different
  exact (correct x).symm.trans ((congrArg read same).trans (correct y))

/-- A rule may vary with the public record. It cannot distinguish two worlds
within a single record. This gives an exact test for a feasible response. -/
theorem act_from_record_iff (record : H → R) (works : H → A → Prop) :
    (∃ plan : R → A, ∀ h, works h (plan (record h))) ↔
    (∀ r, ∃ a, ∀ h, record h = r → works h a) := by
  constructor
  · rintro ⟨plan, good⟩ r
    refine ⟨plan r, ?_⟩
    intro h eq
    rw [← eq]
    exact good h
  · intro common
    exact ⟨fun r => Classical.choose (common r),
      fun h => Classical.choose_spec (common (record h)) h rfl⟩

/-- H contains the possibilities compatible with one prior record.
A history may produce several replies. After may include costs of asking. -/
def Covers (reply : H → Q → Prop) (after : H → Q → A → Prop)
    (plan : Q → A) : Prop :=
  ∀ h q, reply h q → after h q (plan q)

theorem inquiry_iff (reply : H → Q → Prop) (after : H → Q → A → Prop) :
    (∃ plan, Covers reply after plan) ↔
    (∀ q, ∃ a, ∀ h, reply h q → after h q a) := by
  constructor
  · rintro ⟨plan, good⟩ q
    exact ⟨plan q, fun h => good h q⟩
  · intro common
    exact ⟨fun q => Classical.choose (common q),
      fun h q => Classical.choose_spec (common q) h⟩

/-- Even a costly or delayed refusal is covered, provided it adds no options.
If the office creates a new option, this hypothesis deserves fresh scrutiny. -/
theorem silence_bound (before : H → A → Prop) (reply : H → Q → Prop)
    (after : H → Q → A → Prop) (silent : Q)
    (possible : ∀ h, reply h silent)
    (noNew : ∀ h a, after h silent a → before h a)
    (guarantee : ∃ plan, Covers reply after plan) :
    ∃ a, ∀ h, before h a := by
  obtain ⟨plan, good⟩ := guarantee
  exact ⟨plan silent, fun h => noNew h _ (good h silent (possible h))⟩

/-- Adding a previously omitted history can destroy a common choice.
Deleting a history cannot destroy an existing witness, with options fixed. -/
theorem fewer_histories (works : H → A → Prop) (small large : H → Prop)
    (included : ∀ h, small h → large h)
    (witness : ∃ a, ∀ h, large h → works h a) :
    ∃ a, ∀ h, small h → works h a := by
  obtain ⟨a, ok⟩ := witness
  exact ⟨a, fun h hs => ok h (included h hs)⟩

/-- Idealized menu problem: a fully informed respondent can send a reliable
message selecting a workable act. No cost, delay or refusal is modeled here. -/
def MenuCovers (works : H → A → Prop) (menu : List A) : Prop :=
  ∀ h, ∃ a ∈ menu, works h a

def MessageCovers (works : H → A → Prop) (messages : List Q)
    (decode : Q → A) : Prop :=
  ∀ h, ∃ q ∈ messages, works h (decode q)

/-- The image of a successful message vocabulary covers the histories. -/
theorem message_image_covers (works : H → A → Prop) (messages : List Q)
    (decode : Q → A) :
    MessageCovers works messages decode ↔ MenuCovers works (messages.map decode) := by
  constructor
  · intro good h
    obtain ⟨q, hq, hw⟩ := good h
    exact ⟨decode q, List.mem_map.mpr ⟨q, hq, rfl⟩, hw⟩
  · intro good h
    obtain ⟨a, ha, hw⟩ := good h
    obtain ⟨q, hq, eq⟩ := List.mem_map.mp ha
    exact ⟨q, hq, eq.symm ▸ hw⟩

/-- Any lower bound on cover size bounds the number of available messages.
Use a list of distinct message labels when interpreting length as cardinality. -/
theorem message_budget_lower_bound (works : H → A → Prop) (k : Nat)
    (lower : ∀ menu, MenuCovers works menu → k ≤ menu.length)
    (messages : List Q) (decode : Q → A)
    (good : MessageCovers works messages decode) : k ≤ messages.length := by
  have bound := lower (messages.map decode) ((message_image_covers works messages decode).mp good)
  simpa using bound

/-- If the vocabulary can be freely chosen, the menu itself can serve as
the vocabulary. Together with the lower bound this makes it attainable. -/
theorem cover_is_own_vocabulary (works : H → A → Prop) (menu : List A)
    (good : MenuCovers works menu) :
    MessageCovers works menu (fun a : A => a) := by
  exact good

end Inquiry

namespace Room

inductive Access where
  | stairs | stepFree
  deriving DecidableEq

inductive Venue where
  | upstairs | downstairs
  deriving DecidableEq

/-- The stairs user can reach either room. The other reader needs a level route. -/
def fits (free : Bool) (h : Access) (v : Venue) : Prop :=
  match v with
  | .upstairs => h = .stairs
  | .downstairs => free = true

theorem privacy_with_access :
    (¬ ∃ read : Unit → Access, ∀ h : Access, read () = h) ∧
    (∃ v, ∀ h, fits true h v) := by
  constructor
  · exact no_decoder (fun _ : Access => ()) (fun h => h)
      .stairs .stepFree rfl (by decide)
  · exact ⟨.downstairs, fun _ => rfl⟩

theorem lost_room : ¬ ∃ v, ∀ h, fits false h v := by
  rintro ⟨v, good⟩
  have h := good .stepFree
  cases v <;> simp [fits] at h

end Room

namespace Office

structure Act where
  officer : Nat
  matter : Nat
  revision : Nat
  deriving DecidableEq

structure Mandate where
  act : Act
  start : Nat
  last : Nat
  revokedAt : Option Nat

def InForce (m : Mandate) (a : Act) (now : Nat) : Prop :=
  m.act = a ∧ m.start ≤ now ∧ now ≤ m.last ∧
    ∀ t, m.revokedAt = some t → now < t

/-- The owner is responsible for obtaining a response. The office may
still need a separate mandate to perform the act under consideration. -/
structure Work where
  owner : Nat
  due : Nat
  objections : List Nat
  losses : List Nat
  deriving DecidableEq

def pass (w : Work) (next : Nat) (accepted : Bool) : Work :=
  if accepted then { w with owner := next } else w

theorem refusal_keeps_owner (w : Work) (next : Nat) :
    pass w next false = w := by rfl

theorem continuity (w : Work) (next : Nat) (accepted : Bool) :
    (pass w next accepted).due = w.due ∧
    (pass w next accepted).objections = w.objections ∧
    (pass w next accepted).losses = w.losses := by
  cases accepted <;> exact ⟨rfl, rfl, rfl⟩

theorem successor_needs_authority (m : Mandate) (w : Work) (a : Act)
    (next now : Nat) (old : m.act.officer = w.owner) (different : next ≠ w.owner)
    (takes : a.officer = (pass w next true).owner) : ¬ InForce m a now := by
  intro valid
  have eq : a.officer = next := takes
  exact different (eq.symm.trans ((congrArg Act.officer valid.1).symm.trans old))

theorem revoked_blocks (m : Mandate) (a : Act) (now t : Nat)
    (revoked : m.revokedAt = some t) (past : t ≤ now) : ¬ InForce m a now := by
  intro valid
  exact (Nat.not_lt_of_ge past) (valid.2.2.2 t revoked)

end Office
end Eosphorus

#print axioms Eosphorus.message_image_covers
#print axioms Eosphorus.message_budget_lower_bound
#print axioms Eosphorus.cover_is_own_vocabulary
#print axioms Eosphorus.no_decoder
#print axioms Eosphorus.act_from_record_iff
#print axioms Eosphorus.inquiry_iff
#print axioms Eosphorus.silence_bound
#print axioms Eosphorus.fewer_histories
#print axioms Eosphorus.Room.privacy_with_access
#print axioms Eosphorus.Room.lost_room
#print axioms Eosphorus.Office.refusal_keeps_owner
#print axioms Eosphorus.Office.continuity
#print axioms Eosphorus.Office.successor_needs_authority
#print axioms Eosphorus.Office.revoked_blocks

namespace Eosphorus.Relations

/-- Identifiers are supplied, never inferred from spelling. The verb is part
of the claim. The formalism cannot tell whether a witness was accurate. -/
structure Claim where
  subject : Nat
  verb : Nat
  object : Nat
  occasion : Nat
  deriving DecidableEq

/-- A ledger records which origin affirms or contests an exact claim.
Different publications may have the same origin. -/
abbrev Ledger := Claim → Nat → Bool → Prop

def Unopposed (l : Ledger) (c : Claim) : Prop := ¬ ∃ root, l c root false

def SupportedUnopposed (l : Ledger) (c : Claim) : Prop :=
  (∃ root, l c root true) ∧ Unopposed l c

/-- Compatibility name. This says nothing about opportunity, truth or authority. -/
abbrev Clear := SupportedUnopposed

def TwoOrigins (l : Ledger) (c : Claim) : Prop :=
  ∃ i j, l c i true ∧ l c j true ∧ i ≠ j

def add (l : Ledger) (target : Claim) (origin : Nat) (side : Bool) : Ledger :=
  fun c i b => l c i b ∨ (c = target ∧ i = origin ∧ b = side)

theorem repeat_changes_nothing (l : Ledger) (c : Claim) (i : Nat)
    (side : Bool) (already : l c i side) : add l c i side = l := by
  funext d j b
  apply propext
  constructor
  · rintro (old | ⟨rfl, rfl, rfl⟩)
    · exact old
    · exact already
  · exact Or.inl

theorem one_origin_is_insufficient (l : Ledger) (c : Claim) (root : Nat)
    (common : ∀ i, l c i true → i = root) : ¬ TwoOrigins l c := by
  rintro ⟨i, j, hi, hj, ne⟩
  exact ne ((common i hi).trans (common j hj).symm)

theorem objection_blocks_clearance (l : Ledger) (c : Claim) (i : Nat) :
    ¬ Clear (add l c i false) c := by
  intro cleared
  exact cleared.2 ⟨i, Or.inr ⟨rfl, rfl, rfl⟩⟩

/-- A concrete countermodel to silently replacing a verb, person or date. -/
theorem evidence_does_not_transfer (a b : Claim) (different : a ≠ b) :
    ∃ l : Ledger, Clear l a ∧ ¬ Clear l b := by
  refine ⟨fun c i side => c = a ∧ i = 0 ∧ side = true, ?_, ?_⟩
  · constructor
    · exact ⟨0, rfl, rfl, rfl⟩
    · rintro ⟨_, _, _, impossible⟩
      cases impossible
  · rintro ⟨⟨_, eq, _, _⟩, _⟩
    exact different eq.symm

/-- An identical file is compatible with opposite decisions about a mandate.
This is a separation of inputs. It does not settle who should issue a grant. -/
theorem clear_record_does_not_decide_authority
    (l : Ledger) (c : Claim) (a : Office.Act) (now : Nat) (clear : Clear l c) :
    ∃ live blocked : Office.Mandate, Clear l c ∧ Office.InForce live a now ∧
       ¬ Office.InForce blocked a now := by
  refine ⟨⟨a, now, now, none⟩, ⟨a, now, now, some now⟩, clear, ?_, ?_⟩
  · refine ⟨rfl, Nat.le_refl _, Nat.le_refl _, ?_⟩
    intro t impossible
    cases impossible
  · exact Office.revoked_blocks _ _ _ now rfl (Nat.le_refl _)

end Eosphorus.Relations

#print axioms Eosphorus.Relations.repeat_changes_nothing
#print axioms Eosphorus.Relations.one_origin_is_insufficient
#print axioms Eosphorus.Relations.objection_blocks_clearance
#print axioms Eosphorus.Relations.evidence_does_not_transfer
#print axioms Eosphorus.Relations.clear_record_does_not_decide_authority

namespace Eosphorus.Shared

/-- Two residents, two times, two possible schedules. The residents need
opposite times. Changing the schedule exchanges which resident needs which. -/
def need (world resident : Bool) : Bool :=
  if resident then !world else world

/-- Holds are exclusive, advance reservations. -/
abbrev Holds := Bool → Bool → Prop

def Exclusive (book : Holds) : Prop :=
  ∀ time, ¬ (book false time ∧ book true time)

def Serves (book : Holds) (world : Bool) : Prop :=
  ∀ resident, book resident (need world resident)

theorem each_resident_alone (resident : Bool) :
    ∃ book : Holds, Exclusive book ∧ ∀ world, book resident (need world resident) := by
  refine ⟨fun p _ => p = resident, ?_, fun _ => rfl⟩
  intro _ both
  have impossible : false = true := both.1.trans both.2.symm
  cases impossible

theorem each_schedule_separately (world : Bool) :
    ∃ book : Holds, Exclusive book ∧ Serves book world := by
  refine ⟨fun p t => t = need world p, ?_, fun _ => rfl⟩
  intro t both
  have impossible : need world false = need world true := both.1.symm.trans both.2
  cases world <;> cases impossible

theorem no_single_advance_book :
    ¬ ∃ book : Holds, Exclusive book ∧ ∀ world, Serves book world := by
  rintro ⟨book, exclusive, covers⟩
  exact exclusive false ⟨covers false false, covers true true⟩

end Eosphorus.Shared

#print axioms Eosphorus.Shared.each_resident_alone
#print axioms Eosphorus.Shared.each_schedule_separately
#print axioms Eosphorus.Shared.no_single_advance_book

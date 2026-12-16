import Care

/-! CARE-002. Audit a recorded choice against two snapshots. The inputs are
authenticated confirmations and still-relevant destination objections.
No authority to execute a payment follows from this audit. -/
set_option autoImplicit false
namespace Eosphorus.Selection
open Eosphorus.Care

structure Instruction where
  target : Award
  destination : Nat
  amount : Nat
  deriving DecidableEq

structure Confirmation where
  id : Nat
  item : Instruction
  issued : Nat
  filed : Nat
  expires : Nat
  deriving DecidableEq

/-- A challenge concerns a destination for this case and person, across
changes to the award revision or balance. A date means independently cleared. -/
structure Objection where
  matter : Nat
  person : Nat
  destination : Nat
  filed : Nat
  cleared : Option Nat
  deriving DecidableEq

structure File where
  confirmations : List Confirmation
  objections : List Objection
  deriving DecidableEq

def blocks (o : Objection) (i : Instruction) (t : Nat) : Bool :=
  decide (o.matter = i.target.matter ∧ o.person = i.target.person ∧
    o.destination = i.destination ∧ o.filed ≤ t) &&
  !(o.cleared.any fun k => decide (o.filed < k ∧ k ≤ t))

def remainder (c : Case) (t : Nat) : Option Nat :=
  match balance c.amount (finding c t) with
  | .short n => some n
  | _ => none

def usable (c : Case) (f : File) (t : Nat) (e : Confirmation) : Bool :=
  decide (c.duty.since ≤ t ∧ e.item.target = award c ∧
    remainder c t = some e.item.amount ∧ e.issued ≤ e.filed ∧
    e.filed ≤ t ∧ t ≤ e.expires) &&
  !(f.objections.any fun o => blocks o e.item t)

/-- Multiple confirmations may support a single instruction. -/
def options (c : Case) (f : File) (t : Nat) : List Instruction :=
  ((f.confirmations.filter (usable c f t)).map Confirmation.item).eraseDups

structure Choice where
  owner : Nat
  tenure : Nat
  tick : Nat
  cited : List Confirmation
  chosen : Instruction
  deriving DecidableEq

def listed (s : Choice) := s.cited.map Confirmation.item

def matchesFile (c : Case) (f : File) (s : Choice) (t : Nat) : Bool :=
  decide ((listed s).Perm (options c f t))

/-- Reconstruct the evidence at selection. At the second date the same
instructions need current support, possibly from renewed confirmations. -/
def stands (c : Case) (f : File) (s : Choice) (now : Nat) : Bool :=
  decide (s.owner = c.duty.work.owner ∧ s.tenure = c.duty.serial ∧
    c.duty.since ≤ s.tick ∧ s.tick ≤ now ∧ s.chosen ∈ listed s) &&
  s.cited.all (fun e => decide (e ∈ f.confirmations) && usable c f s.tick e) &&
  matchesFile c f s s.tick && matchesFile c f s now

theorem coverage (c : Case) (f : File) (s : Choice) (now : Nat)
    (ok : stands c f s now = true) :
    (listed s).Perm (options c f s.tick) ∧ (listed s).Perm (options c f now) := by
  simp only [stands, matchesFile, Bool.and_eq_true, decide_eq_true_eq] at ok
  exact ⟨ok.1.2, ok.2⟩

theorem omission (c : Case) (f : File) (s : Choice) (now : Nat) (i : Instruction)
    (available : i ∈ options c f s.tick ∨ i ∈ options c f now)
    (absent : i ∉ listed s) : stands c f s now = false := by
  cases h : stands c f s now with
  | false => rfl
  | true =>
    obtain ⟨before, after⟩ := coverage c f s now h
    exact False.elim (absent (available.elim before.mem_iff.mpr after.mem_iff.mpr))

theorem dated_citation (c : Case) (f : File) (s : Choice) (now : Nat)
    (ok : stands c f s now = true) (e : Confirmation) (cited : e ∈ s.cited) :
    e ∈ f.confirmations ∧ e.filed ≤ s.tick ∧ s.tick ≤ e.expires ∧
    remainder c s.tick = some e.item.amount := by
  simp only [stands, Bool.and_eq_true] at ok
  have fact := List.all_eq_true.mp ok.1.1.2 e cited
  simp only [usable, Bool.and_eq_true, decide_eq_true_eq] at fact
  exact ⟨fact.1, fact.2.1.2.2.2.2.1, fact.2.1.2.2.2.2.2, fact.2.1.2.2.1⟩

theorem changed_menu (c : Case) (f : File) (s : Choice) (now : Nat)
    (different : ¬ (options c f s.tick).Perm (options c f now)) :
    stands c f s now = false := by
  cases h : stands c f s now with
  | false => rfl
  | true =>
    obtain ⟨a,b⟩ := coverage c f s now h
    exact False.elim (different (a.symm.trans b))

theorem changed_amount (o : Objection) (i : Instruction) (t n : Nat) :
    blocks o {i with amount := n} t = blocks o i t := by rfl

theorem challenged (c : Case) (f : File) (e : Confirmation) (o : Objection)
    (t : Nat) (inFile : o ∈ f.objections) (live : blocks o e.item t = true) :
    usable c f t e = false := by
  have veto : f.objections.any (fun x => blocks x e.item t) = true :=
    List.any_eq_true.mpr ⟨o, inFile, live⟩
  simp [usable, veto]

end Eosphorus.Selection
#print axioms Eosphorus.Selection.coverage
#print axioms Eosphorus.Selection.omission
#print axioms Eosphorus.Selection.dated_citation
#print axioms Eosphorus.Selection.changed_menu
#print axioms Eosphorus.Selection.changed_amount
#print axioms Eosphorus.Selection.challenged

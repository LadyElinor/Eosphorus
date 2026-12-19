import Std

set_option autoImplicit false
namespace Eosphorus.Witnesses

/-- One route lists every origin needed to support this particular claim. -/
abbrev Route := List Nat
def apart (a b : Route) : Bool := a.all fun o => !(b.contains o)
def pair (yes no : List Route) : Bool := yes.any fun a => no.any (apart a)
def pooled (yes no : List Route) : Bool := apart yes.flatten no.flatten

theorem pair_iff (yes no : List Route) :
    pair yes no = true ↔ ∃ a ∈ yes, ∃ b ∈ no, ∀ o ∈ a, o ∉ b := by
  simp [pair, apart, List.any_eq_true, List.all_eq_true]

theorem more_routes (yes no extraYes extraNo : List Route)
    (found : pair yes no = true) :
    pair (yes ++ extraYes) (no ++ extraNo) = true := by
  obtain ⟨a, ha, b, hb, sep⟩ := (pair_iff _ _).mp found
  exact (pair_iff _ _).mpr ⟨a, by simp [ha], b, by simp [hb], sep⟩

theorem pool_sufficient (a b : Route) (yes no : List Route)
    (ha : a ∈ yes) (hb : b ∈ no) (clean : pooled yes no = true) :
    pair yes no = true := by
  simp [pooled, apart, List.all_eq_true] at clean
  exact (pair_iff _ _).mpr ⟨a, ha, b, hb, fun o ho => clean a ha o ho b hb⟩

theorem common_origin (yes no : List Route) (o : Nat)
    (hy : ∀ a ∈ yes, o ∈ a) (hn : ∀ b ∈ no, o ∈ b) :
    pair yes no ≠ true := by
  intro found
  obtain ⟨a, ha, b, hb, sep⟩ := (pair_iff _ _).mp found
  exact sep o (hy a ha) (hn b hb)

-- Shared listed origins need not form an equivalence relation.
def shared (a b : Route) : Bool := !(apart a b)

def bridgeLineage (r : Nat) : Route :=
  if r = 0 then [0] else if r = 1 then [0,1] else [1]

theorem bridged_overlap_not_transitive :
    shared (bridgeLineage 0) (bridgeLineage 1) = true ∧
    shared (bridgeLineage 1) (bridgeLineage 2) = true ∧
    shared (bridgeLineage 0) (bridgeLineage 2) = false := by decide

/-- No partition can encode all three literal pairwise observations exactly. -/
theorem no_exact_bridge_partition (family : Nat → Nat)
    (exactness : ∀ a b : Nat, shared (bridgeLineage a) (bridgeLineage b) = true ↔
      family a = family b) : False := by
  have hab := (exactness 0 1).mp (by decide)
  have hbc := (exactness 1 2).mp (by decide)
  have hac := (exactness 0 2).mpr (hab.trans hbc)
  have no : shared (bridgeLineage 0) (bridgeLineage 2) = false := by decide
  rw [no] at hac
  contradiction

end Eosphorus.Witnesses
#print axioms Eosphorus.Witnesses.pair_iff
#print axioms Eosphorus.Witnesses.more_routes
#print axioms Eosphorus.Witnesses.pool_sufficient
#print axioms Eosphorus.Witnesses.common_origin
#print axioms Eosphorus.Witnesses.bridged_overlap_not_transitive
#print axioms Eosphorus.Witnesses.no_exact_bridge_partition

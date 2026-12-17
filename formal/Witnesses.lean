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
  have dis : ∀ x ∈ yes.flatten, x ∉ no.flatten := by
    simpa [pooled, apart, List.all_eq_true] using clean
  apply (pair_iff _ _).mpr
  refine ⟨a, ha, b, hb, ?_⟩
  intro o hoa hob
  have left : o ∈ yes.flatten := List.mem_flatten.mpr ⟨a, ha, hoa⟩
  have right : o ∈ no.flatten := List.mem_flatten.mpr ⟨b, hb, hob⟩
  exact dis o left right

theorem common_origin (yes no : List Route) (o : Nat)
    (hy : ∀ a ∈ yes, o ∈ a) (hn : ∀ b ∈ no, o ∈ b) :
    pair yes no ≠ true := by
  intro found
  obtain ⟨a, ha, b, hb, sep⟩ := (pair_iff _ _).mp found
  exact sep o (hy a ha) (hn b hb)

end Eosphorus.Witnesses
#print axioms Eosphorus.Witnesses.pair_iff
#print axioms Eosphorus.Witnesses.more_routes
#print axioms Eosphorus.Witnesses.pool_sufficient
#print axioms Eosphorus.Witnesses.common_origin

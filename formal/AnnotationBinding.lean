import Std

namespace Eosphorus.AnnotationBinding

structure Key where
  filing : Nat
  subject : Nat
  office : Nat
  role : Nat
  revision : Nat
  deriving DecidableEq, Repr

structure Annotation where
  key : Key
  start : Nat
  ending : Nat
  resumed : Nat
  observed : Nat
  deriving DecidableEq, Repr

def Bound (key : Key) (a : Annotation) : Prop :=
  a.key = key ∧ a.start ≤ a.ending ∧ a.ending < a.resumed ∧ a.resumed ≤ a.observed

instance (key : Key) (a : Annotation) : Decidable (Bound key a) := by
  unfold Bound
  infer_instance

/-- A short filing label is a lookup key, not an identity warrant. -/
def select (key : Key) (rows : List Annotation) : Option Annotation :=
  match rows.filter (fun a => a.key.filing == key.filing) with
  | [a] => if Bound key a then some a else none
  | _ => none

/-- Any accepted annotation is bound. The model does not authenticate records. -/
theorem selected_is_bound (key : Key) (rows : List Annotation) (a : Annotation)
    (h : select key rows = some a) : Bound key a := by
  unfold select at h
  split at h
  · rename_i candidate _
    split at h
    · rename_i valid
      have eq : candidate = a := Option.some.inj h
      simpa [← eq] using valid
    · contradiction
  · contradiction

theorem no_annotation (key : Key) : select key [] = none := by rfl

theorem valid_singleton (key : Key) (a : Annotation) (h : Bound key a) :
    select key [a] = some a := by
  have same : a.key = key := h.1
  simp [select, same, h]

theorem duplicate_short_key_rejected (key : Key) (a b : Annotation)
    (ha : a.key.filing = key.filing) (hb : b.key.filing = key.filing) :
    select key [a,b] = none ∧ select key [b,a] = none := by
  simp [select, ha, hb]

theorem selected_chronology (key : Key) (rows : List Annotation) (a : Annotation)
    (h : select key rows = some a) :
    a.ending < a.resumed ∧ a.resumed ≤ a.observed :=
  (selected_is_bound key rows a h).2.2

theorem selected_identity (key : Key) (rows : List Annotation) (a : Annotation)
    (h : select key rows = some a) : a.key = key :=
  (selected_is_bound key rows a h).1

#print axioms selected_is_bound
#print axioms no_annotation
#print axioms valid_singleton
#print axioms duplicate_short_key_rejected
#print axioms selected_chronology
#print axioms selected_identity

end Eosphorus.AnnotationBinding

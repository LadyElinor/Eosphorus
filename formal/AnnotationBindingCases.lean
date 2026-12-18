import AnnotationBinding

namespace Eosphorus.AnnotationBinding

def row : Key := ⟨1,2,3,4,5⟩
def valid : Annotation := ⟨row,1,3,5,10⟩
def other : Annotation := ⟨⟨1,9,3,4,5⟩,1,3,5,10⟩
def late : Annotation := ⟨row,1,3,12,10⟩

example : Bound row valid := by decide
example : ¬ Bound row other := by decide
example : ¬ Bound row late := by decide
example : select row [valid] = some valid := by decide
example : select row [other] = none := by decide
example : select row [late] = none := by decide
example : select row [valid,other] = none := by decide
example : select row [other,valid] = none := by decide
example : select row [] = none := by decide

end Eosphorus.AnnotationBinding

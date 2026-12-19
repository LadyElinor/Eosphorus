import Std

namespace Eosphorus.ComparisonCells

/-- Supplied integer scores: method × aid. Only descriptive differences. -/
structure Scores where
  referencePlain : Int
  candidatePlain : Int
  referenceAided : Int
  candidateAided : Int

def diagonal (s : Scores) : Int := s.candidateAided - s.referencePlain
def methodPlain (s : Scores) : Int := s.candidatePlain - s.referencePlain
def methodAided (s : Scores) : Int := s.candidateAided - s.referenceAided
def aidReference (s : Scores) : Int := s.referenceAided - s.referencePlain
def aidCandidate (s : Scores) : Int := s.candidateAided - s.candidatePlain

theorem diagonal_via_method (s : Scores) :
    diagonal s = methodPlain s + aidCandidate s := by
  simp only [diagonal, methodPlain, aidCandidate]
  omega

theorem diagonal_via_aid (s : Scores) :
    diagonal s = aidReference s + methodAided s := by
  simp only [diagonal, aidReference, methodAided]
  omega

theorem interaction_identity (s : Scores) :
    methodAided s - methodPlain s = aidCandidate s - aidReference s := by
  simp only [methodAided, methodPlain, aidCandidate, aidReference]
  omega

def positive : Scores := ⟨3, 4, 3, 4⟩
def negative : Scores := ⟨3, 2, 5, 4⟩

/-- Identical diagonal observations, opposite fixed-aid method contrasts. -/
theorem same_observations_opposite_contrasts :
    positive.referencePlain = negative.referencePlain ∧
    positive.candidateAided = negative.candidateAided ∧
    0 < methodPlain positive ∧ 0 < methodAided positive ∧
    methodPlain negative < 0 ∧ methodAided negative < 0 := by decide

/-- A positive diagonal can accompany a negative method contrast at both levels. -/
theorem diagonal_not_method_improvement :
    0 < diagonal negative ∧ methodPlain negative < 0 ∧ methodAided negative < 0 := by
  decide

#print axioms diagonal_via_method
#print axioms diagonal_via_aid
#print axioms interaction_identity
#print axioms same_observations_opposite_contrasts
#print axioms diagonal_not_method_improvement
end Eosphorus.ComparisonCells

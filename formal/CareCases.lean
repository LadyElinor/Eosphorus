import Care

/-! Fictional reimbursement. These are reports of the same alleged credit. -/
set_option autoImplicit false
namespace Eosphorus.CareCases
open Eosphorus.Care Eosphorus.Continuity

def base : Case := ⟨⟨⟨1,10,[41],[73]⟩,7,3,0,0,1,2,[],true⟩,9,100,4,6,[],none⟩
def full : Report := ⟨award base, 12, ⟨100, 3⟩, 3⟩
def less : Report := ⟨award base, 9, ⟨60, 3⟩, 4⟩
def disputed : Case := { base with reports := [full, full, less] }
def offer (who : Nat) : Offer :=
  let a := task base.duty who
  ⟨who, some ⟨a,1,0,4⟩,
    ⟨some ⟨⟨a,4,10,none⟩,4⟩, some ⟨a,4,10,none⟩, []⟩⟩
def moved : Case := handoff disputed (offer 2) 5
def ruling : Ruling := ⟨4, 6, 7, [less, full], full.credit⟩
def resolved : Case := { moved with ruling := some ruling }
def atDesk (rs : List Report) (n : Nat) : Plan := plan { base with reports := rs } n

example : (plan base 3).amountStatus = .unknown := by decide
example : (atDesk [full, full] 3).amountStatus = .exactCredit := by decide
example : (atDesk [less] 5).amountStatus = .short 40 := by decide
example : (atDesk [{full with credit := ⟨110,3⟩}] 5).amountStatus = .excess 10 := by decide
example : (atDesk [{full with credit := ⟨100,4⟩}] 5).amountStatus = .unknown := by decide
example : (atDesk [{full with award := {full.award with person := 8}}] 5).amountStatus =
    .unknown := by decide
example : (atDesk [{full with award := {full.award with revision := 4}}] 5).amountStatus =
    .unknown := by decide
example : (plan disputed 3).amountStatus = .exactCredit ∧
    (plan disputed 4).amountStatus = .disputed ∧ (plan disputed 4).fullByDeadline = none := by decide
example : (atDesk [less,full] 5).amountStatus = .disputed := by decide
example : (atDesk [full,{less with credit := ⟨100,4⟩}] 5).amountStatus = .disputed := by decide
example : (plan moved 5).payer = 2 ∧ (plan moved 5).reconciliation = some 4 ∧
    (plan moved 5).objections = [(41,4)] ∧ moved.duty.callsStopped = true := by decide
example : (plan moved 5).escalate = false ∧ (plan moved 6).escalate = true := by decide
example : handoff disputed (offer 4) 5 = disputed := by decide
example : handoff disputed (offer 2) 7 = disputed := by decide
example : handoff disputed {offer 2 with assent := none} 5 = disputed := by decide
example : (plan resolved 6).amountStatus = .disputed := by decide
example : (plan resolved 7).amountStatus = .exactCredit ∧
    (plan resolved 7).fullByDeadline = some true ∧ (plan resolved 7).objections = [(41,4)] ∧
    (plan resolved 7).escalate = true := by decide
example : finding {moved with ruling := some {ruling with reviewer := 2}} 7 = .disputed := by decide
example : finding {moved with ruling := some {ruling with basis := [full]}} 7 = .disputed := by decide
example : finding {moved with ruling := some {ruling with issued := 3}} 7 = .disputed := by decide
def third : Report := ⟨award base, 17, ⟨80,3⟩, 8⟩
def reopened : Case := {resolved with reports := third :: resolved.reports}
example : finding reopened 7 = .agreed full.credit ∧ finding reopened 8 = .disputed := by decide
example : (atDesk [⟨award base,12,⟨100,11⟩,11⟩] 11).amountStatus = .exactCredit ∧
    (atDesk [⟨award base,12,⟨100,11⟩,11⟩] 11).fullByDeadline = some false := by decide
example : (atDesk [{full with filed := 11}] 11).fullByDeadline = some true := by decide

example : reviewAt moved 4 = none := by decide

end Eosphorus.CareCases

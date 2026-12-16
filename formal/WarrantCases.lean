import Warrants

set_option autoImplicit false
namespace Eosphorus.WarrantCases
open Eosphorus.Warrants

private def notice : Proposal := ⟨⟨3,42,1⟩,.warn⟩
private def hold : Proposal := ⟨notice.act,.protect 7⟩
private def clerk : Proposal := ⟨notice.act,.fault 5 11⟩
private def file (p : Proposal) : File := ⟨p,true,false,false,true,true,true⟩
private def grant (p : Proposal) : Grant := ⟨⟨p.act,18,30,none⟩,p.move⟩
private def ready := {file hold with fit := true}
private def revised : Proposal := {hold with act := {hold.act with revision := 2}}

example : passes notice (file notice) (grant notice) 20 = true := by decide
example : passes hold (file hold) (grant hold) 20 = false := by decide
example : passes hold ready (grant hold) 24 = true := by decide
example : passes clerk {file clerk with fit := true} (grant clerk) 24 = false := by decide
example : passes clerk {file clerk with responsibility := true} (grant clerk) 24 = true := by decide
example : passes hold {file hold with responsibility := true} (grant hold) 24 = false := by decide
example : passes hold ready (grant notice) 24 = false := by decide
example : passes revised {ready with subject := revised} (grant hold) 24 = false := by decide
example : passes revised ready (grant revised) 24 = false := by decide
example : passes {hold with move := .protect 8} ready (grant ⟨hold.act,.protect 8⟩) 24 = false := by decide
example : passes clerk {file clerk with subject := ⟨clerk.act,.fault 6 11⟩, responsibility := true}
    (grant clerk) 24 = false := by decide
example : passes hold ready ⟨⟨hold.act,18,30,some 24⟩,hold.move⟩ 24 = false := by decide
example : passes notice {file notice with duty := false} (grant notice) 20 = false := by decide

private def reply : Reply := ⟨hold,9,3,20,23,some 17,true,false⟩
example : opportunity hold 9 24 6 30 reply = true := by decide
example : opportunity hold 9 24 6 30 {reply with answered := 24} = false := by decide
example : opportunity hold 9 26 6 30 {reply with answered := 25} = false := by decide
example : opportunity hold 9 24 6 30 {reply with office := 4} = false := by decide
example : opportunity hold 9 24 6 30 {reply with reasons := none} = false := by decide
example : opportunity hold 8 24 6 30 reply = false := by decide
example : opportunity revised 9 24 6 30 reply = false := by decide
example : passes hold ready (grant hold) 25 = true ∧ opportunity hold 9 25 6 30 reply = false := by decide

example : passes notice {file notice with danger := false} (grant notice) 20 = false := by decide
example : opportunity hold 9 24 0 24 reply = true := by decide
example : opportunity hold 9 0 0 0 {reply with arrived := 0, answered := 0} = false := by decide

end Eosphorus.WarrantCases

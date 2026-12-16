import Power

/-!
Book III. A fictional county. Day 30 is the inclusive expiry. The council
votes on day 35. All offices, versions, resource schedules and gates below
are invented for testing, including the alternate independent commission.
-/
set_option autoImplicit false
namespace Eosphorus.Depot
open Eosphorus.Power Eosphorus.Continuity Eosphorus.Office

-- A single interim extension, one continuing owner, two administrative routes.
-- The clerk is 1, treasurer 2, transport board 3 and outside commissioner 4.
def lease : Duty := ⟨⟨1, 30, [8], []⟩, 17, 1, 0, 0, 6, 6, [9], false⟩

def file (who : Nat) (start : Nat) (endDay : Nat) : Resources :=
  let a := task lease who
  ⟨some ⟨⟨a, 18, 30, none⟩, 18⟩,
   some ⟨a, 19, 30, none⟩, [⟨a, 9, start, start, endDay⟩]⟩

def viaClerk : Route := ⟨2, [1], 16, 6, fun _ => file 2 20 30⟩
def viaBoard : Route := ⟨2, [3], 21, 6, fun _ => file 2 20 30⟩
def routes := [viaClerk, viaBoard]

example : earliest (ready lease viaClerk) 19 = none := by decide
example : earliest (ready lease viaClerk) 30 = some 20 := by decide
example : earliest (ready lease viaBoard) 30 = some 21 := by decide
example : ready lease viaClerk 24 = true ∧ ready lease viaClerk 25 = false := by decide
example : earliest (ready lease { viaClerk with informed := 25 }) 30 = none := by decide
example : earliest (ready lease { viaClerk with resources := fun _ => file 2 24 24 })
    30 = some 24 := by decide
example : earliest (ready lease { viaClerk with resources := fun _ => file 2 25 30 })
    30 = none := by decide
-- Evidence may change. The first date survives a gap in later availability.
def gap : Route := { viaClerk with resources := fun t =>
  if t = 21 then { file 2 20 30 with staff := none } else file 2 20 30 }
example : ready lease gap 21 = false ∧ ready lease gap 22 = true ∧
    earliest (ready lease gap) 30 = some 20 := by decide
example : usable lease 25 viaClerk = false := by decide
example : possible lease 35 routes = false := by decide
example : veto lease 20 routes 2 true = true := by decide
example : veto lease 20 routes 1 true = false := by decide
example : veto lease 20 routes 3 true = false := by decide
example : indispensable lease 20 routes 2 = true ∧ veto lease 20 routes 2 false = false := by
  decide
example : veto lease 24 routes 2 true = true := by decide
example : veto lease 25 routes 2 true = false := by decide
example : veto lease 20 [] 2 true = false := by decide

-- Two absences can jointly block all routes even if neither alone is decisive.
example : possible lease 20 (without routes 1) = true ∧
    possible lease 20 (without routes 3) = true ∧
    possible lease 20 (without (without routes 1) 3) = false := by decide

-- Add a third route. Opening one day too late, relying on the wrong grant
-- or still needing the treasurer each fails to supply a timely bypass.
def outside : Route := ⟨4, [], 20, 6, fun _ => file 4 24 30⟩
def tooLate : Route := { outside with resources := fun _ => file 4 25 30 }
def wrongGrant : Route := { outside with resources := fun _ =>
  { file 4 24 30 with grant := (file 2 24 30).grant } }
example : veto lease 20 (outside :: routes) 2 true = false := by decide
example : veto lease 20 (tooLate :: routes) 2 true = true := by decide
example : veto lease 20 (wrongGrant :: routes) 2 true = true := by decide
example : veto lease 20 ({ outside with otherDesks := [2] } :: routes) 2 true = true := by
  decide

-- Desk 1 issues two versions of an estimate concerning day 12. Different
-- offices receive them at different times. Receipt need not change a decision.
def notice (who rev t : Nat) : Notice := ⟨⟨1, 7, 17, 12⟩, rev, who, t⟩
def old : Notice := notice 2 1 16
def amend : Notice := notice 2 2 23
def brief : Decision := ⟨41, 2, 20, old⟩
def schedule : Decision := ⟨42, 2, 21, old⟩
def issued : Register := ⟨[notice 1 1 14, old, notice 1 2 22], [brief, schedule], []⟩
def reached : Register := { issued with mail := issued.mail ++ [amend] }
def partlyReviewed : Register := { reached with reviews := [⟨brief, amend, 24⟩] }

example : asOf issued.mail 1 22 = [notice 1 1 14, notice 1 2 22] := by decide
example : asOf reached.mail 2 20 = [old] := by decide
example : asOf reached.mail 2 23 = [old, amend] := by decide
example : delivered issued brief amend 24 = false := by decide
example : delivered reached brief amend 22 = false := by decide
example : pending reached brief amend 23 = true := by decide
example : pending partlyReviewed brief amend 23 = true := by decide
example : pending partlyReviewed brief amend 24 = false := by decide
example : pending partlyReviewed schedule amend 24 = true := by decide
example : pending { reached with reviews := [⟨brief, amend, 22⟩] } brief amend 24 = true := by
  decide
example : pending { reached with reviews := [⟨brief, notice 2 3 23, 24⟩] } brief amend 24 =
    true := by decide
example : delivered reached brief (notice 1 2 22) 24 = false := by decide
example : relies { reached with mail := [amend] } brief = false := by decide

/-- All the listed decisions received the revision at their office. The source
has corrected its own file and one actual review is recorded. One is still due. -/
theorem one_review_short :
    notice 1 2 22 ∈ asOf partlyReviewed.mail 1 24 ∧
    partlyReviewed.decisions.all (fun d => relies partlyReviewed d &&
      delivered partlyReviewed d amend 24) = true ∧
    reconsidered partlyReviewed brief amend 24 = true ∧
    pending partlyReviewed schedule amend 24 = true := by decide

-- One route is indexed. The next has no entry. Two worlds give the same hits.
def surveyed (i : Nat) : Bool := decide (i = 1)
example : index surveyed (fun _ => true) 2 = false ∧
    index surveyed (fun _ => false) 2 = false := by decide
example : index surveyed (fun _ => true) 1 = true := by decide

end Eosphorus.Depot

#print axioms Eosphorus.Depot.one_review_short

"""Replay one observable policy probe against the baseline and two weakened rules."""
from pathlib import Path
import subprocess
import tempfile

root = Path(__file__).resolve().parent
rules, _, proofs = (root / "Reservation.lean").read_text().partition("theorem no_approval")
fixtures, _, examples = (root / "ReservationCases.lean").read_text().partition("example :")
if not proofs or not examples or fixtures.count("import Reservation\n") != 1:
    raise ValueError("Review the reservation fixture boundaries")
source = ("import SelectionCases\n" + rules + "\nend Eosphorus.Reservation\n"
          + fixtures.split("import SelectionCases\n", 1)[1])
checks = [
    ("one hold", "held.isNone && eligible k r", "(held.isNone || held.isSome) && eligible k r",
     "(batch key none [first,second]).length = 1"),
    ("approval scope", "g.choice = r.choice ∧", "",
     "accept key none {first with approval := second.approval} = none"),
]
with tempfile.TemporaryDirectory() as directory:
    for label, old, new, probe in checks:
        if source.count(old) != 1:
            raise ValueError(f"Expected one target for {label}")
        for body, expected in [(source, "true"), (source.replace(old, new), "false")]:
            path = Path(directory) / "Probe.lean"
            path.write_text(body + f"\nexample : decide ({probe}) = {expected} := by decide\n"
                            + "end Eosphorus.ReservationCases\n")
            subprocess.run(["lean", "-DwarningAsError=true", str(path)], check=True)
        print(f"Detected changed outcome for {label}")

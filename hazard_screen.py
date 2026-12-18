"""Keep a conservative review trigger separate from an established hazard.

The fields are supplied observations.  This model does not decide whether a
phrase match is appropriate, authenticate evidence, or infer a person's
consent.  It isolates one rule: matching a screen may open review, but the
match does not supply the conditions named by the resulting questions.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class HazardScreen:
    matched: bool
    consent_absent: bool
    correction_loop_absent: bool
    depletion_observed: bool


def review_triggered(screen: HazardScreen) -> bool:
    return screen.matched


def established_hazards(screen: HazardScreen) -> tuple[str, ...]:
    """Return only conditions supplied as observed after a matching screen."""
    if not screen.matched:
        return ()
    hazards = []
    if screen.consent_absent:
        hazards.append("scale_without_consent")
    if screen.correction_loop_absent:
        hazards.append("no_correction_loop")
    if screen.depletion_observed:
        hazards.append("amplified_under_depletion")
    return tuple(hazards)


def counterexample() -> dict[str, object]:
    screened_but_cleared = HazardScreen(True, False, False, False)
    screened_and_supported = HazardScreen(True, True, True, True)
    return {
        "same_trigger": review_triggered(screened_but_cleared)
        == review_triggered(screened_and_supported),
        "cleared_findings": established_hazards(screened_but_cleared),
        "supported_findings": established_hazards(screened_and_supported),
    }


if __name__ == "__main__":
    print(counterexample())

"""Coverage of a supplied appointment statement, not proof of appointment."""
from dataclasses import dataclass


def _day(day: int) -> None:
    if type(day) is not int or day < 0:
        raise ValueError("day must be a nonnegative integer")


def _district(district: str) -> None:
    if not isinstance(district, str) or not district.strip():
        raise ValueError("district is required")


@dataclass(frozen=True)
class AppointmentWindow:
    district: str
    start: int
    end: int

    def __post_init__(self) -> None:
        _district(self.district)
        _day(self.start)
        _day(self.end)
        if self.start >= self.end:
            raise ValueError("service interval must be nonempty")


@dataclass(frozen=True)
class ReportingObservation:
    reporting_district: str
    publication_day: int
    appointment: AppointmentWindow | None = None

    def __post_init__(self) -> None:
        _district(self.reporting_district)
        _day(self.publication_day)
        if self.appointment is not None and not isinstance(
            self.appointment, AppointmentWindow
        ):
            raise ValueError("appointment must be an explicit window")

    def report_view(self) -> tuple[str, int]:
        return self.reporting_district, self.publication_day


def covers_statement(record: ReportingObservation, district: str, day: int) -> bool:
    """Test a supplied service window, not record availability or actual service.

    False means this statement does not cover the query; it does not
    establish absence. The record is assumed already supplied.
    """
    _district(district)
    _day(day)
    window = record.appointment
    return (
        window is not None
        and window.district == district
        and window.start <= day < window.end
    )

from dataclasses import dataclass
from math import isfinite


def check(name, value, upper=float("inf")):
    if type(value) not in (float, int) or not isfinite(value) or not 0 <= value <= upper:
        raise ValueError(f"{name} must be finite and in [0, {upper}]")


@dataclass(frozen=True)
class District:
    district_id: str
    population: int
    required_hours: float
    existing_hours: float
    additional_capacity: float
    deprivation_index: float
    benefit_per_hour: float
    access_index: float
    uncertainty: float

    def __post_init__(self):
        if not isinstance(self.district_id, str) or not self.district_id.strip():
            raise ValueError("Missing district ID")
        if type(self.population) is not int or self.population <= 0:
            raise ValueError("Population must be a positive integer")
        for name in ("required_hours", "existing_hours", "additional_capacity", "benefit_per_hour"):
            check(name, getattr(self, name))
        for name in ("deprivation_index", "access_index", "uncertainty"):
            check(name, getattr(self, name), 1)
        if self.benefit_per_hour == 0:
            raise ValueError("Benefit must be positive")

    @property
    def unmet(self):
        return max(0, self.required_hours - self.existing_hours)

    @property
    def cap(self):
        return min(self.unmet, self.additional_capacity)

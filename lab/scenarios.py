from dataclasses import asdict
from random import Random

from .model import District


def generate(seed=20261217, count=12):
    if type(seed) is not int or type(count) is not int or count < 1:
        raise ValueError("Use an integer seed and a positive integer count")
    rng = Random(seed)
    for i in range(count):
        population = rng.randint(10, 100) * 1000
        rate = rng.randint(4, 20) / 100
        intensity = rng.choice((0.5, 1.0, 1.5))
        need = round(population * rate * intensity, 2)
        district = District(
            f"SIM-{i+1:02}", population, need,
            round(need * rng.randint(10, 85) / 100, 2),
            round(need * rng.randint(5, 80) / 100, 2),
            rng.randint(0, 100) / 100, rng.randint(1, 5),
            rng.randint(0, 100) / 100, rng.randint(5, 25) / 100,
        )
        yield district, dict(asdict(district), burden_rate=rate,
                             hours_per_case=intensity, unmet_hours=round(district.unmet, 2),
                             useful_cap=round(district.cap, 2), seed=seed)


def example(labels, values):
    return tuple(District(label, *row, 0.5, 0) for label, row in zip(labels, values, strict=True))


A = example("ABC", [(1000, 60, 30, 10, 0, 2), (2000, 90, 0, 90, 1, 1),
                    (3000, 150, 60, 90, 0, 3)])
D = example("XYZ", [(2000, 100, 40, 60, 1, 1), (3000, 200, 80, 120, 0.5, 2),
                    (5000, 300, 120, 180, 0, 3)])

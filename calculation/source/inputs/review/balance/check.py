"""Reproduce the historical comparisons in README.md. No path or fit is modified."""
from hashlib import sha256
import json
from pathlib import Path

root = Path(__file__).resolve().parent
raw = (root/'../../source/parameters.json').read_bytes()
parameters = json.loads(raw)
flight = parameters['flight']
kg_per_lb = 0.45359237


def compare(name, mass, length, diameter):
    """Use the recovery team's fractions and the 1973 dimensionless radii."""
    nose = flight['boosterNose']
    transverse = 11.35e6 * (mass / 72732) * (length / 1741)**2
    roll = 0.21e6 * (mass / 72732) * (diameter / 142.3)**2
    return dict(
        scenario=name, kg=mass, length_in=length, diam_in=diameter,
        early_burnout_in=[round(nose + length * c, 2) for c in (0.58, 0.59)],
        recovery_proxy_in=round(nose + 0.59 * length + 16, 2),
        I_pitch_scaled_kg_m2=round(transverse),
        I_roll_scaled_kg_m2=round(roll),
    )


# Mixed-era diagnostic only. Component scopes and sources appear in the note.
partial_lb = 144008.7 + 290 + 3200 + 5700 + 3700 + 11700 + 8500
mass = parameters['spent']
print(json.dumps(dict(
    parameter_sha256=sha256(raw).hexdigest(),
    partial_mixed_sum_lb=partial_lb,
    excess_over_draft_lb=round(partial_lb - mass / kg_per_lb, 1),
    illustrative=[
        compare('Shared geometry', mass, flight['boosterLength'], flight['boosterDia']),
        compare('Data Book height and width', mass, 45.4 / 0.0254, 3.65 / 0.0254),
        compare('IA142 length, shared width', mass, 1789.6, flight['boosterDia']),
        compare('Kanner et al.', 192000 * kg_per_lb, 149.16 * 12, 12.17 * 12),
    ],
), indent=2))

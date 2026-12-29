"""Verifica las decisiones del experimento acústico en dos configuraciones."""
import csv
from math import asin, degrees, radians, sin
from pathlib import Path

rows = list(csv.DictReader(Path(__file__).with_name("escenas.csv").open()))
assert len(rows) == 18 and len({(r['name'], r['lanes']) for r in rows}) == 18
reject = {'silence': 3, 'clipping': 2, 'dead_channel': 3, 'off_frequency': 4}
valid = 0
for r in rows:
    if r['name'] in reject:
        assert r['valid'] == '0' and int(r['reason']) == reject[r['name']]
        continue
    assert r['valid'] == '1' and r['reason'] == '0'
    if r['name'] == 'broadside':
        assert round(float(r['uncompensated_phase_deg']), 1) == 22.5
    expected_phase = 360 * 1000 * .08 * sin(radians(float(r['truth_angle_deg']))) / 343
    assert abs(float(r['phase_deg']) - expected_phase) <= 2
    angle = degrees(asin(float(r['phase_deg']) * 343 / (360 * 1000 * .08)))
    assert abs(float(r['angle_deg']) - angle) <= 1
    assert abs(float(r['angle_deg']) - float(r['truth_angle_deg'])) <= 1
    valid += 1
assert valid == 10
print("PASS 10 estimaciones y 8 rechazos")

"""EPA range, efficiency and charging time of model-year 2012-2024 electric vehicles (used EVs) - fueleconomy.gov.
Source file: https://www.fueleconomy.gov/feg/epadata/vehicles.csv.zip.  Run: python3 build_dataset.py"""
import csv, os, sys, statistics, zipfile
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), '/root/carsite/freebies/data/_lib']  # common.py: next to this file or in _lib
from common import fetch, write, save_stats, pct, LICENSE_OURS, TODAY

OUT = os.path.dirname(os.path.abspath(__file__))
RETRIEVED = os.environ.get('RETRIEVED', '2026-11-28')
z = fetch('https://www.fueleconomy.gov/feg/epadata/vehicles.csv.zip', 'vehicles.csv.zip')
with zipfile.ZipFile(z) as zf:
    raw = list(csv.DictReader(zf.read('vehicles.csv').decode('utf-8', 'replace').splitlines()))


def f(x):
    try:
        v = float(x)
        return int(v) if v == int(v) else round(v, 1)
    except (TypeError, ValueError):
        return None


rows = []
for x in raw:
    y = int(x['year'])
    if not 2012 <= y <= 2024 or x['atvType'] != 'EV':
        continue
    rows.append({'epa_id': int(x['id']), 'year': y, 'make': x['make'], 'model': x['model'], 'base_model': x['baseModel'],
                 'vehicle_class': x['VClass'], 'drive': x['drive'], 'motor': x['evMotor'],
                 'epa_range_mi': f(x['range']), 'range_city_mi': f(x['rangeCity']), 'range_highway_mi': f(x['rangeHwy']),
                 'kwh_per_100mi': f(x['combE']), 'mpge_combined': f(x['comb08']), 'mpge_city': f(x['city08']), 'mpge_highway': f(x['highway08']),
                 'charge_240v_hours': f(x['charge240']) or None, 'annual_fuel_cost_usd_epa': f(x['fuelCost08'])})
rows.sort(key=lambda r: (r['year'], r['make'], r['model'], r['epa_id']))
cols = list(rows[0].keys())
meta = {'title': 'Used EV range and efficiency: EPA data for model-year 2012-2024 electric vehicles', 'rows': len(rows),
        'source': 'U.S. EPA and U.S. DOE, fueleconomy.gov - vehicles.csv (https://www.fueleconomy.gov/feg/download.shtml)',
        'source_file_last_modified': '2026-11-20', 'retrieved': RETRIEVED, 'built': TODAY, 'license': LICENSE_OURS,
        'source_license': 'U.S. federal government work (EPA/DOE), public domain in the U.S.',
        'notes': 'EPA range is for a NEW vehicle with a new battery; a used EV\'s real range depends on battery health, weather and driving. '
                 'One row per EPA-tested configuration. charge_240v_hours = EPA-listed time to charge at 240 V (blank when EPA lists none).'}
write(OUT, 'used-ev-range-efficiency-2012-2024', cols, rows, meta)

med = lambda xs: statistics.median(xs) if xs else None
rng = lambda y: [r['epa_range_mi'] for r in rows if r['year'] == y and r['epa_range_mi']]
n = lambda y: sum(1 for r in rows if r['year'] == y)
car = [r for r in rows if r['kwh_per_100mi']]
eff = sorted(car, key=lambda r: (r['kwh_per_100mi'], -r['year']))
lng = sorted([r for r in rows if r['epa_range_mi']], key=lambda r: (-r['epa_range_mi'], r['year']))
o300 = lambda y: pct(sum(1 for r in rows if r['year'] == y and (r['epa_range_mi'] or 0) >= 300), n(y))
trucks = [r for r in rows if 'Pickup' in r['vehicle_class'] and r['kwh_per_100mi']]
small = [r for r in rows if r['vehicle_class'] in ('Compact Cars', 'Midsize Cars', 'Subcompact Cars') and r['kwh_per_100mi']]
facts = [
    f'{len(rows)} EPA-tested EV configurations from model years 2012-2024 ({n(2012)} in 2012, {n(2024)} in 2024) from {len(set(r["make"] for r in rows))} makes.',
    f'Median EPA range rose from {med(rng(2012))} miles (2012) to {med(rng(2018))} (2018) and {med(rng(2024))} miles (2024).',
    f'{o300(2024)}% of 2024 EV configurations are rated at 300+ miles, vs {o300(2018)}% in 2018.',
    f'Longest EPA range in the set: {lng[0]["year"]} {lng[0]["make"]} {lng[0]["model"]} at {lng[0]["epa_range_mi"]} miles.',
    f'Most efficient: {eff[0]["year"]} {eff[0]["make"]} {eff[0]["model"]} at {eff[0]["kwh_per_100mi"]} kWh/100 mi. '
    f'Median electric pickup uses {med([r["kwh_per_100mi"] for r in trucks])} kWh/100 mi vs {med([r["kwh_per_100mi"] for r in small])} for compact/midsize cars.',
]
POP = [('Nissan', 'Leaf'), ('Tesla', 'Model 3'), ('Tesla', 'Model Y'), ('Tesla', 'Model S'), ('Chevrolet', 'Bolt'), ('Chevrolet', 'Bolt EUV'),
       ('Volkswagen', 'ID.4'), ('Hyundai', 'Kona Electric'), ('Hyundai', 'Ioniq 5'), ('Kia', 'Niro Electric'), ('Kia', 'Soul Electric'), ('Kia', 'EV6'), ('Ford', 'Mustang Mach-E'),
       ('BMW', 'i3'), ('Jaguar', 'I-Pace'), ('Audi', 'e-tron'), ('Polestar', '2'), ('Fiat', '500e'), ('Ford', 'F-150 Lightning')]
prev = []
for mk, bm in POP:
    rs = [r for r in rows if r['make'] == mk and (r['model'].startswith(bm) or r['base_model'] == bm) and r['epa_range_mi']]
    if bm == 'Bolt':
        rs = [r for r in rs if 'EUV' not in r['model']]
    if rs:
        ys = sorted(set(r['year'] for r in rs))
        prev.append([mk + ' ' + bm, f'{ys[0]}-{ys[-1]}', min(r['epa_range_mi'] for r in rs), max(r['epa_range_mi'] for r in rs),
                     min(r['kwh_per_100mi'] for r in rs if r['kwh_per_100mi']), len(rs)])
save_stats(OUT, {'base': 'used-ev-range-efficiency-2012-2024', 'rows': len(rows), 'cols': cols, 'facts': facts,
                 'key': [['EV configurations', str(len(rows))], ['Median range 2012', f'{med(rng(2012))} mi'], ['Median range 2024', f'{med(rng(2024))} mi'],
                         ['Makes', str(len(set(r["make"] for r in rows)))]],
                 'preview_title': 'Preview: EPA range of common used EVs (min-max across years and versions)',
                 'preview': {'cols': ['model', 'model_years', 'range_min_mi', 'range_max_mi', 'best_kwh_per_100mi', 'configs'], 'rows': prev}})

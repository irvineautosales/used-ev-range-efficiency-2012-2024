# Used EV range and efficiency: EPA data for model-year 2012-2024 electric vehicles

The EPA-rated range, city and highway range, energy use (kWh per 100 miles), MPGe and 240-volt charging time of every electric vehicle configuration from model years 2012 to 2024 - a reference for anyone comparing used EVs. Taken from the official fueleconomy.gov file.

- **Dataset page:** https://www.irvineautosales.com/tools/used-ev-range-efficiency-2012-2024/
- **Publisher:** Irvine Used Cars (irvineautosales.com), Irvine, California
- **Source:** U.S. EPA and U.S. DOE, fueleconomy.gov (vehicles.csv) - https://www.fueleconomy.gov/feg/download.shtml
- **Source data as of / retrieved:** fueleconomy.gov file updated 2026-11-20 / retrieved 2026-11-28
- **Coverage:** United States, battery-electric vehicles, model years 2012-2024
- **License of this processed dataset:** CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/) - please credit "Irvine Used Cars, irvineautosales.com" and link to the dataset page.
- **License of the source:** U.S. federal government work (EPA/DOE), public domain in the U.S.

## Files

- `used-ev-range-efficiency-2012-2024.csv` - 763 rows, 109 KB
- `used-ev-range-efficiency-2012-2024.json` - 763 rows, 324 KB
- `build_dataset.py` + `common.py` - the scripts that download the official source files and rebuilds everything (Python 3, standard library only).

## Data dictionary

### `used-ev-range-efficiency-2012-2024.csv` / `.json`

| Column | Description |
|---|---|
| `epa_id` | fueleconomy.gov vehicle record id. |
| `year` | Model year. |
| `make` | Manufacturer brand. |
| `model` | Model name and version as EPA lists it. |
| `base_model` | EPA base model name. |
| `vehicle_class` | EPA size class. |
| `drive` | Drive type. |
| `motor` | Electric motor description from EPA (e.g. "80 kW DCPM"). |
| `epa_range_mi` | EPA combined range in miles (new vehicle). |
| `range_city_mi` | EPA city range in miles. |
| `range_highway_mi` | EPA highway range in miles. |
| `kwh_per_100mi` | Electricity use, kWh per 100 miles (lower is better). |
| `mpge_combined` | Combined MPGe. |
| `mpge_city` | City MPGe. |
| `mpge_highway` | Highway MPGe. |
| `charge_240v_hours` | EPA-listed time to charge at 240 V, hours (blank when not listed). |
| `annual_fuel_cost_usd_epa` | EPA estimated annual electricity cost in USD (EPA price and 15,000 miles/year assumptions). |

## Method and caveats

- EPA range is for a new car with a new battery. A used EV can have less range because of battery wear; ask for a battery health report.
- One row per EPA configuration (wheels, battery and motor options are separate rows).
- Real-world range also drops in cold weather and at sustained highway speed.
- Plug-in hybrids are not included here; see the used car fuel economy dataset for them.

## Key findings (computed from this release)

1. 763 EPA-tested EV configurations from model years 2012-2024 (8 in 2012, 266 in 2024) from 42 makes.
2. Median EPA range rose from 82.0 miles (2012) to 212.5 (2018) and 282.5 miles (2024).
3. 40.6% of 2024 EV configurations are rated at 300+ miles, vs 20.8% in 2018.
4. Longest EPA range in the set: 2022 Lucid Air Dream R AWD w/19 inch wheels at 520 miles.
5. Most efficient: 2023 Hyundai Ioniq 6 Long range RWD (18 inch Wheels) at 23.6 kWh/100 mi. Median electric pickup uses 47.9 kWh/100 mi vs 31.4 for compact/midsize cars.

## How to cite

Irvine Used Cars (2026). *Used EV range and efficiency: EPA data for model-year 2012-2024 electric vehicles* (release 2026-11-28). Based on U.S. EPA and U.S. DOE, fueleconomy.gov (vehicles.csv). https://www.irvineautosales.com/tools/used-ev-range-efficiency-2012-2024/

This dataset is provided as-is for information; it is not legal, tax or safety advice. Always confirm with the official source.

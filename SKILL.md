---
name: 0-667-one-la38-11d-push-button-four-seasonal-cases-a-66-7-point-safety-margin
description: 'Data comparison report: 0 → 0.667: One LA38-11D Push-Button, Four Seasonal Cases, a 66.7-Point Safety-Margin Gap. 2 dependency-free calculators with step-by-step formulas, units, thresholds and sample cases. Run python/node scripts under src/ locally; no network access required.'
triggers:
  - '0 → 0.667: One LA38-11D Push-Button, Four Seasonal Cases, a 66.7-Point Safety-Margin Gap'
  - 'LA38-11D push button'
  - 'GB/T 14048.5'
  - 'overall safety margin'
  - 'seasonal operating conditions'
  - 'IP40 IP65 IP67 rating'
  - 'e2-low_voltage_apparatus-05-074--el-5389'
  - 'el-06-028--el-1218'
---

# 0 → 0.667: One LA38-11D Push-Button, Four Seasonal Cases, a 66.7-Point Safety-Margin Gap

[![Domain](https://img.shields.io/badge/domain-Electrical-%26-Power-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-EL-06-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

Four reproducible parameter sets, ten calculation steps: the winter case trips the warning threshold while summer and extreme cases both cap out at 0.667.

Domain: **Electrical & Power / 电气与电力** (`EL`), sub-category `EL-06` (Lighting & ELV). Article `TRD-01884`, key `el-06-season-la38-11d-safety-margin-4-cases`.

## What this skill provides

- 2 real calculators, each implemented as a pure function in `src/<slug>.js` (CommonJS `calculate(inputs, units)`) and `src/<slug>.py` (Python `calculate(inputs, units)`).
- Every call returns `{ outputs, steps, status, triggered_threshold_index }`; `steps` is a numbered, fully substituted formula chain suitable for audit trails.
- `data/sample_cases.json` holds 5 typical operating cases per calculator; `data/chart_data.json` (trend reports) holds the raw comparison series.
- Zero network calls, zero external dependencies, zero data retention.

## Tools, inputs and outputs

### `EL-5389` — GB/T 14048.5 Control Circuit Devices & Pushbutton Pilot Light Specification Check — LA38-11D 24 V Illuminated Pushbutton (IP40/IP65)

- Slug: `e2-low_voltage_apparatus-05-074--el-5389` · Site: https://www.supercalculator.top/calc/e2-low_voltage_apparatus-05-074--el-5389 · Standard: `EXT2-GBT140485`
- Source: `src/e2-low_voltage_apparatus-05-074--el-5389.js` / `src/e2-low_voltage_apparatus-05-074--el-5389.py`
- Inputs:
  - `operating_voltage` (number, default `24`, unit `V`, allowed: V / kV / mV)
  - `rated_operational_current` (number, default `3`, unit `A`, allowed: A / mA / kA)
  - `rated_thermal_current` (number, default `10`, unit `A`, allowed: A / mA)
  - `load_current` (number, default `0.8`, unit `A`, allowed: A / mA)
  - `lamp_power` (number, default `1.2`, unit `W`, allowed: W / mW / kW)
  - `lamp_voltage` (number, default `24`, unit `V`, allowed: V / mV)
  - `lamp_count` (number, default `1`, unit `1`, allowed: 1)
  - `contact_resistance` (number, default `50`, unit `mΩ`, allowed: mΩ / Ω / kΩ)
  - `conductor_cross_section` (number, default `1`, unit `mm²`, allowed: mm² / cm² / in²)
  - `conductor_length` (number, default `20`, unit `m`, allowed: m / ft / mm / in)
  - `ambient_temperature` (number, default `40`, unit `°C`, allowed: °C)
  - `rated_electrical_life` (number, default `100`, unit `万次`, allowed: 万次 / 次)
  - `required_operations` (number, default `60`, unit `万次`, allowed: 万次 / 次)
  - `operation_frequency` (number, default `300`, unit `次/h`, allowed: 次/h)
  - `ip_rating` (select, default `IP65`, unit `-`, allowed: -)
  - `utilization_category` (select, default `AC-15`, unit `-`, allowed: -)
  - `environment_class` (select, default `dry_indoor`, unit `-`, allowed: -)
- Outputs:
  - `lamp_current_a` (unit `A`, precision 4)
  - `total_load_current_a` (unit `A`, precision 4)
  - `current_load_factor` (unit `1`, precision 4)
  - `contact_power_w` (unit `W`, precision 4)
  - `terminal_temp_rise_k` (unit `K`, precision 3)
  - `terminal_temperature_c` (unit `°C`, precision 3)
  - `voltage_drop_v` (unit `V`, precision 4)
  - `voltage_drop_percent` (unit `%`, precision 3)
  - `derated_electrical_life_10k` (unit `万次`, precision 3)
  - `life_margin_ratio` (unit `1`, precision 4)
  - `ip_adequacy_index` (unit `1`, precision 3)
  - `overall_safety_margin` (unit `1`, precision 4, PRIMARY)

### `EL-1218` — Fire Alarm Loop Load Calculator

- Slug: `el-06-028--el-1218` · Site: https://www.supercalculator.top/calc/el-06-028--el-1218 · Standard: `REF-EL-06`
- Source: `src/el-06-028--el-1218.js` / `src/el-06-028--el-1218.py`
- Inputs:
  - `detector_count` (number, default `80`, unit `只`, allowed: 只 / pcs)
  - `detector_current` (number, default `0.5`, unit `mA`, allowed: mA / A / μA)
  - `utilization_factor` (number, default `0.8`, unit `empty`, allowed: empty)
  - `margin_factor` (number, default `1.2`, unit `empty`, allowed: empty)
  - `loop_rated_current` (number, default `500`, unit `mA`, allowed: mA / A)
  - `loop_voltage` (number, default `24`, unit `V`, allowed: V / mV / kV)
  - `protected_area` (number, default `500`, unit `m²`, allowed: m² / ft² / cm²)
- Outputs:
  - `loop_load_current` (unit `mA`, precision 3, PRIMARY)
  - `load_ratio` (unit `%`, precision 2)
  - `loop_power` (unit `W`, precision 4)
  - `lpd` (unit `W/m²`, precision 6)
  - `current_density` (unit `mA/m²`, precision 6)
  - `max_detectors` (unit `只`, precision 0)
  - `spare_capacity` (unit `只`, precision 0)

## When to use

- Answering quantitative questions in Electrical & Power / Lighting & ELV, especially unit conversions and threshold interpretation.
- Reproducing any number in the linked Insights article from first principles.
- Building an auditable calculation chain; each `steps` entry carries `formula`, `substituted`, `value` and `unit`.
- Cross-checking against the hosted calculators at https://www.supercalculator.top/calc/<slug> or exporting a PDF report with an audit chain.

## Commands (local scripts)

```bash
# Run every calculator against its sample_cases (no install needed)
node src/run_all.js

# One calculator, Node
node -e 'const {calculate}=require("./src/e2-low_voltage_apparatus-05-074--el-5389.js"); console.log(calculate({"operating_voltage":24,"rated_operational_current":3,"rated_thermal_current":10,"load_current":0.8,"lamp_power":1.2,"lamp_voltage":24,"lamp_count":1,"contact_resistance":50,"conductor_cross_section":1,"conductor_length":20,"ambient_temperature":40,"rated_electrical_life":100,"required_operations":60,"operation_frequency":300,"ip_rating":"IP65","utilization_category":"AC-15","environment_class":"dry_indoor"}, {"operating_voltage":"V","rated_operational_current":"A","rated_thermal_current":"A","load_current":"A","lamp_power":"W","lamp_voltage":"V","lamp_count":"1","contact_resistance":"mΩ","conductor_cross_section":"mm²","conductor_length":"m","ambient_temperature":"°C","rated_electrical_life":"万次","required_operations":"万次","operation_frequency":"次/h"}));'

# One calculator, Python
python -c "import runpy; m=runpy.run_path('src/e2-low_voltage_apparatus-05-074--el-5389.py'); print(m['calculate']({'operating_voltage': 24, 'rated_operational_current': 3, 'rated_thermal_current': 10, 'load_current': 0.8, 'lamp_power': 1.2, 'lamp_voltage': 24, 'lamp_count': 1, 'contact_resistance': 50, 'conductor_cross_section': 1, 'conductor_length': 20, 'ambient_temperature': 40, 'rated_electrical_life': 100, 'required_operations': 60, 'operation_frequency': 300, 'ip_rating': 'IP65', 'utilization_category': 'AC-15', 'environment_class': 'dry_indoor'}, {'operating_voltage': 'V', 'rated_operational_current': 'A', 'rated_thermal_current': 'A', 'load_current': 'A', 'lamp_power': 'W', 'lamp_voltage': 'V', 'lamp_count': '1', 'contact_resistance': 'mΩ', 'conductor_cross_section': 'mm²', 'conductor_length': 'm', 'ambient_temperature': '°C', 'rated_electrical_life': '万次', 'required_operations': '万次', 'operation_frequency': '次/h'}))"

# Open the offline interactive preview
# double-click preview.html (single file, no CDN)
```

## Citation & DOI

This repository is registered under three primary DOIs:

- Zenodo: [10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952)
- Kaggle: [10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451)
- HuggingFace: [10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Reference

- Full report: https://www.supercalculator.top/insights/el-06-season-la38-11d-safety-margin-4-cases
- MCP config example: `mcp-config.json` (stateless JSON-RPC, zero-retention)
- License: MIT © TRANSCEND DATA LLC

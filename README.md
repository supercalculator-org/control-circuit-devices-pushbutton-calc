**English** | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 → 0.667: One LA38-11D Push-Button, Four Seasonal Cases, a 66.7-Point Safety-Margin Gap

[![Domain](https://img.shields.io/badge/domain-Electrical-%26-Power-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-EL-06-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite or download this repository using the three registered DOIs above.

**Four reproducible parameter sets, ten calculation steps: the winter case trips the warning threshold while summer and extreme cases both cap out at 0.667.**

| Field | Value |
| --- | --- |
| Content type | `data_trend_report` (trend) |
| Domain | Electrical & Power / 电气与电力 (`EL`) |
| Sub-category | Lighting & ELV / 照明与弱电 (`EL-06`) |
| Calculators | 2 |
| Article ID | `TRD-01884` |
| License | MIT © TRANSCEND DATA LLC |

## Key takeaways

> Same model, same load, same environment class — change only the operating voltage and rated operational current, and the overall safety margin jumps from 0 to 0.667. The winter/low-temperature case is the only one that falls below the threshold.

### Questions answered in the full report

- **Why does the winter case return a safety margin of exactly 0?**
- **What is the relationship between 0.333 and 0.667?**
- **Can the 0.667 from the extreme case be used for normal selection?**
- **Does this data actually measure the effect of temperature?**

## Formula & parameter matrix

### Inputs

| Calculator | Input key | Type | Default | Unit | Allowed units |
| --- | --- | --- | ---: | --- | --- |
| `e2-low_voltage_apparatus-05-074--el-5389` | `operating_voltage` | number | 24 | V | V, kV, mV |
| `e2-low_voltage_apparatus-05-074--el-5389` | `rated_operational_current` | number | 3 | A | A, mA, kA |
| `e2-low_voltage_apparatus-05-074--el-5389` | `rated_thermal_current` | number | 10 | A | A, mA |
| `e2-low_voltage_apparatus-05-074--el-5389` | `load_current` | number | 0.8 | A | A, mA |
| `e2-low_voltage_apparatus-05-074--el-5389` | `lamp_power` | number | 1.2 | W | W, mW, kW |
| `e2-low_voltage_apparatus-05-074--el-5389` | `lamp_voltage` | number | 24 | V | V, mV |
| `e2-low_voltage_apparatus-05-074--el-5389` | `lamp_count` | number | 1 | 1 | 1 |
| `e2-low_voltage_apparatus-05-074--el-5389` | `contact_resistance` | number | 50 | mΩ | mΩ, Ω, kΩ |
| `e2-low_voltage_apparatus-05-074--el-5389` | `conductor_cross_section` | number | 1 | mm² | mm², cm², in² |
| `e2-low_voltage_apparatus-05-074--el-5389` | `conductor_length` | number | 20 | m | m, ft, mm, in |
| `e2-low_voltage_apparatus-05-074--el-5389` | `ambient_temperature` | number | 40 | °C | °C |
| `e2-low_voltage_apparatus-05-074--el-5389` | `rated_electrical_life` | number | 100 | 万次 | 万次, 次 |
| `e2-low_voltage_apparatus-05-074--el-5389` | `required_operations` | number | 60 | 万次 | 万次, 次 |
| `e2-low_voltage_apparatus-05-074--el-5389` | `operation_frequency` | number | 300 | 次/h | 次/h |
| `e2-low_voltage_apparatus-05-074--el-5389` | `ip_rating` | select | IP65 | - | - |
| `e2-low_voltage_apparatus-05-074--el-5389` | `utilization_category` | select | AC-15 | - | - |
| `e2-low_voltage_apparatus-05-074--el-5389` | `environment_class` | select | dry_indoor | - | - |
| `el-06-028--el-1218` | `detector_count` | number | 80 | 只 | 只, pcs |
| `el-06-028--el-1218` | `detector_current` | number | 0.5 | mA | mA, A, μA |
| `el-06-028--el-1218` | `utilization_factor` | number | 0.8 | empty | empty |
| `el-06-028--el-1218` | `margin_factor` | number | 1.2 | empty | empty |
| `el-06-028--el-1218` | `loop_rated_current` | number | 500 | mA | mA, A |
| `el-06-028--el-1218` | `loop_voltage` | number | 24 | V | V, mV, kV |
| `el-06-028--el-1218` | `protected_area` | number | 500 | m² | m², ft², cm² |

### Outputs

| Calculator | Output key | Unit | Precision | Primary |
| --- | --- | --- | ---: | :---: |
| `e2-low_voltage_apparatus-05-074--el-5389` | `lamp_current_a` | A | 4 |  |
| `e2-low_voltage_apparatus-05-074--el-5389` | `total_load_current_a` | A | 4 |  |
| `e2-low_voltage_apparatus-05-074--el-5389` | `current_load_factor` | 1 | 4 |  |
| `e2-low_voltage_apparatus-05-074--el-5389` | `contact_power_w` | W | 4 |  |
| `e2-low_voltage_apparatus-05-074--el-5389` | `terminal_temp_rise_k` | K | 3 |  |
| `e2-low_voltage_apparatus-05-074--el-5389` | `terminal_temperature_c` | °C | 3 |  |
| `e2-low_voltage_apparatus-05-074--el-5389` | `voltage_drop_v` | V | 4 |  |
| `e2-low_voltage_apparatus-05-074--el-5389` | `voltage_drop_percent` | % | 3 |  |
| `e2-low_voltage_apparatus-05-074--el-5389` | `derated_electrical_life_10k` | 万次 | 3 |  |
| `e2-low_voltage_apparatus-05-074--el-5389` | `life_margin_ratio` | 1 | 4 |  |
| `e2-low_voltage_apparatus-05-074--el-5389` | `ip_adequacy_index` | 1 | 3 |  |
| `e2-low_voltage_apparatus-05-074--el-5389` | `overall_safety_margin` | 1 | 4 | ✓ |
| `el-06-028--el-1218` | `loop_load_current` | mA | 3 | ✓ |
| `el-06-028--el-1218` | `load_ratio` | % | 2 |  |
| `el-06-028--el-1218` | `loop_power` | W | 4 |  |
| `el-06-028--el-1218` | `lpd` | W/m² | 6 |  |
| `el-06-028--el-1218` | `current_density` | mA/m² | 6 |  |
| `el-06-028--el-1218` | `max_detectors` | 只 | 0 |  |
| `el-06-028--el-1218` | `spare_capacity` | 只 | 0 |  |

### Core formulas (extracted from src/ steps)

| Calculator | Formula |
| --- | --- |
| `e2-low_voltage_apparatus-05-074--el-5389` | — |
| `el-06-028--el-1218` | — |

## Related calculators

Every calculator below is a real, dependency-free implementation in `src/`.

- **[GB/T 14048.5 Control Circuit Devices & Pushbutton Pilot Light Specification Check — LA38-11D 24 V Illuminated Pushbutton (IP40/IP65)](https://www.supercalculator.top/calc/e2-low_voltage_apparatus-05-074--el-5389)** — `EL-5389` / `e2-low_voltage_apparatus-05-074--el-5389`
  - Inputs: operating_voltage (V), rated_operational_current (A), rated_thermal_current (A), load_current (A), lamp_power (W), lamp_voltage (V), lamp_count (1), contact_resistance (mΩ), conductor_cross_section (mm²), conductor_length (m), ambient_temperature (°C), rated_electrical_life (万次), required_operations (万次), operation_frequency (次/h), ip_rating (-), utilization_category (-), environment_class (-)
  - Outputs: lamp_current_a (A), total_load_current_a (A), current_load_factor (1), contact_power_w (W), terminal_temp_rise_k (K), terminal_temperature_c (°C), voltage_drop_v (V), voltage_drop_percent (%), derated_electrical_life_10k (万次), life_margin_ratio (1), ip_adequacy_index (1), overall_safety_margin (1)
  - Standard ref: `EXT2-GBT140485` · Source: `src/e2-low_voltage_apparatus-05-074--el-5389.js`, `src/e2-low_voltage_apparatus-05-074--el-5389.py`
- **[Fire Alarm Loop Load Calculator](https://www.supercalculator.top/calc/el-06-028--el-1218)** — `EL-1218` / `el-06-028--el-1218`
  - Inputs: detector_count (只), detector_current (mA), utilization_factor (empty), margin_factor (empty), loop_rated_current (mA), loop_voltage (V), protected_area (m²)
  - Outputs: loop_load_current (mA), load_ratio (%), loop_power (W), lpd (W/m²), current_density (mA/m²), max_detectors (只), spare_capacity (只)
  - Standard ref: `REF-EL-06` · Source: `src/el-06-028--el-1218.js`, `src/el-06-028--el-1218.py`

## Repository layout

```text
0-667-one-la38-11d-push-button-four-seasonal-cases-a-66-7-point-safety-margin/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## Full report

- Full report (data comparison report): [https://www.supercalculator.top/insights/el-06-season-la38-11d-safety-margin-4-cases](https://www.supercalculator.top/insights/el-06-season-la38-11d-safety-margin-4-cases)

## Quick run

```bash
# Run all calculators against their sample_cases
node src/run_all.js

# Single calculator (Node, CommonJS)
node -e 'const {calculate}=require("./src/e2-low_voltage_apparatus-05-074--el-5389.js"); console.log(calculate({"operating_voltage":24,"rated_operational_current":3,"rated_thermal_current":10,"load_current":0.8,"lamp_power":1.2,"lamp_voltage":24,"lamp_count":1,"contact_resistance":50,"conductor_cross_section":1,"conductor_length":20,"ambient_temperature":40,"rated_electrical_life":100,"required_operations":60,"operation_frequency":300,"ip_rating":"IP65","utilization_category":"AC-15","environment_class":"dry_indoor"}, {"operating_voltage":"V","rated_operational_current":"A","rated_thermal_current":"A","load_current":"A","lamp_power":"W","lamp_voltage":"V","lamp_count":"1","contact_resistance":"mΩ","conductor_cross_section":"mm²","conductor_length":"m","ambient_temperature":"°C","rated_electrical_life":"万次","required_operations":"万次","operation_frequency":"次/h"}));'

# Single calculator (Python)
python -c "import runpy; m=runpy.run_path('src/e2-low_voltage_apparatus-05-074--el-5389.py'); print(m['calculate']({'operating_voltage': 24, 'rated_operational_current': 3, 'rated_thermal_current': 10, 'load_current': 0.8, 'lamp_power': 1.2, 'lamp_voltage': 24, 'lamp_count': 1, 'contact_resistance': 50, 'conductor_cross_section': 1, 'conductor_length': 20, 'ambient_temperature': 40, 'rated_electrical_life': 100, 'required_operations': 60, 'operation_frequency': 300, 'ip_rating': 'IP65', 'utilization_category': 'AC-15', 'environment_class': 'dry_indoor'}, {'operating_voltage': 'V', 'rated_operational_current': 'A', 'rated_thermal_current': 'A', 'load_current': 'A', 'lamp_power': 'W', 'lamp_voltage': 'V', 'lamp_count': '1', 'contact_resistance': 'mΩ', 'conductor_cross_section': 'mm²', 'conductor_length': 'm', 'ambient_temperature': '°C', 'rated_electrical_life': '万次', 'required_operations': '万次', 'operation_frequency': '次/h'}))"
```

## Citation & DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## License

MIT © TRANSCEND DATA LLC. See LICENSE.

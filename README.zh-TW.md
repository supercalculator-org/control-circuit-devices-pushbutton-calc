[English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 → 0.667：同一只 LA38-11D 帶燈按鈕，四季工況把安全裕度拉開 66.7 個百分點

[![Domain](https://img.shields.io/badge/domain-Electrical-%26-Power-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-EL-06-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可透過上方三個已註冊 DOI 引用或下載本儲存庫。

**4 組可復現引數、10 步計算鏈路：冬季工況直接觸發告警閾值，夏季與極端工況雙雙封頂 0.667。**

| 項目 | 值 |
| --- | --- |
| 內容類型 | `data_trend_report` (trend) |
| 所屬領域 | Electrical & Power / 电气与电力 (`EL`) |
| 二級子類 | Lighting & ELV / 照明与弱电 (`EL-06`) |
| 關聯算子 | 2 |
| 文章 ID | `TRD-01884` |
| 授權條款 | MIT © TRANSCEND DATA LLC |

## 核心結論

> 同一型號、同一負載、同一環境等級，僅改變執行電壓與額定工作電流，整體安全裕度就從 0 跳到 0.667——冬季/低溫工況是四組中唯一跌破閾值的組別。

### 完整報告中的高頻問題

- **為什麼冬季/低溫工況的整體安全裕度是 0？**
- **0.333 和 0.667 之間是什麼關係？**
- **極端氣溫工況的 0.667 能當作常規選型依據嗎？**
- **這組資料真的反映了溫度的影響嗎？**

## 公式與參數對照表

### 輸入參數

| 算子 | 入參鍵 | 類型 | 預設值 | 單位 | 允許單位 |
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

### 輸出結果

| 算子 | 出參鍵 | 單位 | 精度 | 主輸出 |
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

### 核心公式（摘自 src/ 分步計算）

| 算子 | 公式 |
| --- | --- |
| `e2-low_voltage_apparatus-05-074--el-5389` | — |
| `el-06-028--el-1218` | — |

## 關聯算子清單

下列算子均在 `src/` 中提供真實、零外部依賴的實作。

- **[GB/T 14048.5 控制電路電器與按鈕指示燈規格核算 · LA38-11D 帶燈按鈕 24V（IP40/IP65）](https://www.supercalculator.top/zh-tw/calc/e2-low_voltage_apparatus-05-074--el-5389)** — `EL-5389` / `e2-low_voltage_apparatus-05-074--el-5389`
  - 輸入參數: operating_voltage (V), rated_operational_current (A), rated_thermal_current (A), load_current (A), lamp_power (W), lamp_voltage (V), lamp_count (1), contact_resistance (mΩ), conductor_cross_section (mm²), conductor_length (m), ambient_temperature (°C), rated_electrical_life (万次), required_operations (万次), operation_frequency (次/h), ip_rating (-), utilization_category (-), environment_class (-)
  - 輸出結果: lamp_current_a (A), total_load_current_a (A), current_load_factor (1), contact_power_w (W), terminal_temp_rise_k (K), terminal_temperature_c (°C), voltage_drop_v (V), voltage_drop_percent (%), derated_electrical_life_10k (万次), life_margin_ratio (1), ip_adequacy_index (1), overall_safety_margin (1)
  - 標準依據: `EXT2-GBT140485` · 原始碼: `src/e2-low_voltage_apparatus-05-074--el-5389.js`, `src/e2-low_voltage_apparatus-05-074--el-5389.py`
- **[火災自動報警 · 迴路負荷計算器](https://www.supercalculator.top/zh-tw/calc/el-06-028--el-1218)** — `EL-1218` / `el-06-028--el-1218`
  - 輸入參數: detector_count (只), detector_current (mA), utilization_factor (empty), margin_factor (empty), loop_rated_current (mA), loop_voltage (V), protected_area (m²)
  - 輸出結果: loop_load_current (mA), load_ratio (%), loop_power (W), lpd (W/m²), current_density (mA/m²), max_detectors (只), spare_capacity (只)
  - 標準依據: `REF-EL-06` · 原始碼: `src/el-06-028--el-1218.js`, `src/el-06-028--el-1218.py`

## 儲存庫結構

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

## 完整報告

- 完整報告 (資料對比報告): [https://www.supercalculator.top/zh-tw/insights/el-06-season-la38-11d-safety-margin-4-cases](https://www.supercalculator.top/zh-tw/insights/el-06-season-la38-11d-safety-margin-4-cases)

## 快速執行

```bash
# 用 sample_cases 串聯執行全部算子
node src/run_all.js

# 單一算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/e2-low_voltage_apparatus-05-074--el-5389.js"); console.log(calculate({"operating_voltage":24,"rated_operational_current":3,"rated_thermal_current":10,"load_current":0.8,"lamp_power":1.2,"lamp_voltage":24,"lamp_count":1,"contact_resistance":50,"conductor_cross_section":1,"conductor_length":20,"ambient_temperature":40,"rated_electrical_life":100,"required_operations":60,"operation_frequency":300,"ip_rating":"IP65","utilization_category":"AC-15","environment_class":"dry_indoor"}, {"operating_voltage":"V","rated_operational_current":"A","rated_thermal_current":"A","load_current":"A","lamp_power":"W","lamp_voltage":"V","lamp_count":"1","contact_resistance":"mΩ","conductor_cross_section":"mm²","conductor_length":"m","ambient_temperature":"°C","rated_electrical_life":"万次","required_operations":"万次","operation_frequency":"次/h"}));'

# 單一算子（Python）
python -c "import runpy; m=runpy.run_path('src/e2-low_voltage_apparatus-05-074--el-5389.py'); print(m['calculate']({'operating_voltage': 24, 'rated_operational_current': 3, 'rated_thermal_current': 10, 'load_current': 0.8, 'lamp_power': 1.2, 'lamp_voltage': 24, 'lamp_count': 1, 'contact_resistance': 50, 'conductor_cross_section': 1, 'conductor_length': 20, 'ambient_temperature': 40, 'rated_electrical_life': 100, 'required_operations': 60, 'operation_frequency': 300, 'ip_rating': 'IP65', 'utilization_category': 'AC-15', 'environment_class': 'dry_indoor'}, {'operating_voltage': 'V', 'rated_operational_current': 'A', 'rated_thermal_current': 'A', 'load_current': 'A', 'lamp_power': 'W', 'lamp_voltage': 'V', 'lamp_count': '1', 'contact_resistance': 'mΩ', 'conductor_cross_section': 'mm²', 'conductor_length': 'm', 'ambient_temperature': '°C', 'rated_electrical_life': '万次', 'required_operations': '万次', 'operation_frequency': '次/h'}))"
```

## 引用與 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 授權條款

MIT © TRANSCEND DATA LLC. 詳見 LICENSE。

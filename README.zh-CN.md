[English](README.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 → 0.667：同一只 LA38-11D 带灯按钮，四季工况把安全裕度拉开 66.7 个百分点

[![Domain](https://img.shields.io/badge/domain-Electrical-%26-Power-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-EL-06-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可通过上方三个已注册 DOI 引用或下载本仓库。

**4 组可复现参数、10 步计算链路：冬季工况直接触发告警阈值，夏季与极端工况双双封顶 0.667。**

| 项目 | 值 |
| --- | --- |
| 内容类型 | `data_trend_report` (trend) |
| 所属领域 | Electrical & Power / 电气与电力 (`EL`) |
| 二级子类 | Lighting & ELV / 照明与弱电 (`EL-06`) |
| 关联算子 | 2 |
| 文章 ID | `TRD-01884` |
| 许可证 | MIT © TRANSCEND DATA LLC |

## 核心结论

> 同一型号、同一负载、同一环境等级，仅改变运行电压与额定工作电流，整体安全裕度就从 0 跳到 0.667——冬季/低温工况是四组中唯一跌破阈值的组别。

### 完整报告中的高频问题

- **为什么冬季/低温工况的整体安全裕度是 0？**
- **0.333 和 0.667 之间是什么关系？**
- **极端气温工况的 0.667 能当作常规选型依据吗？**
- **这组数据真的反映了温度的影响吗？**

## 公式与参数对照表

### 输入参数

| 算子 | 入参键 | 类型 | 默认值 | 单位 | 允许单位 |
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

### 输出结果

| 算子 | 出参键 | 单位 | 精度 | 主输出 |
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

### 核心公式（摘自 src/ 分步计算）

| 算子 | 公式 |
| --- | --- |
| `e2-low_voltage_apparatus-05-074--el-5389` | — |
| `el-06-028--el-1218` | — |

## 关联算子列表

下列算子均在 `src/` 中提供真实、零外部依赖的实现。

- **[GB/T 14048.5 控制电路电器与按钮指示灯规格核算 · LA38-11D 带灯按钮 24V（IP40/IP65）](https://www.supercalculator.top/zh-cn/calc/e2-low_voltage_apparatus-05-074--el-5389)** — `EL-5389` / `e2-low_voltage_apparatus-05-074--el-5389`
  - 输入参数: operating_voltage (V), rated_operational_current (A), rated_thermal_current (A), load_current (A), lamp_power (W), lamp_voltage (V), lamp_count (1), contact_resistance (mΩ), conductor_cross_section (mm²), conductor_length (m), ambient_temperature (°C), rated_electrical_life (万次), required_operations (万次), operation_frequency (次/h), ip_rating (-), utilization_category (-), environment_class (-)
  - 输出结果: lamp_current_a (A), total_load_current_a (A), current_load_factor (1), contact_power_w (W), terminal_temp_rise_k (K), terminal_temperature_c (°C), voltage_drop_v (V), voltage_drop_percent (%), derated_electrical_life_10k (万次), life_margin_ratio (1), ip_adequacy_index (1), overall_safety_margin (1)
  - 标准依据: `EXT2-GBT140485` · 源码: `src/e2-low_voltage_apparatus-05-074--el-5389.js`, `src/e2-low_voltage_apparatus-05-074--el-5389.py`
- **[火灾自动报警 · 回路负荷计算器](https://www.supercalculator.top/zh-cn/calc/el-06-028--el-1218)** — `EL-1218` / `el-06-028--el-1218`
  - 输入参数: detector_count (只), detector_current (mA), utilization_factor (empty), margin_factor (empty), loop_rated_current (mA), loop_voltage (V), protected_area (m²)
  - 输出结果: loop_load_current (mA), load_ratio (%), loop_power (W), lpd (W/m²), current_density (mA/m²), max_detectors (只), spare_capacity (只)
  - 标准依据: `REF-EL-06` · 源码: `src/el-06-028--el-1218.js`, `src/el-06-028--el-1218.py`

## 仓库结构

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

## 完整报告

- 完整报告 (数据对比报告): [https://www.supercalculator.top/zh-cn/insights/el-06-season-la38-11d-safety-margin-4-cases](https://www.supercalculator.top/zh-cn/insights/el-06-season-la38-11d-safety-margin-4-cases)

## 快速运行

```bash
# 用 sample_cases 串联运行全部算子
node src/run_all.js

# 单个算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/e2-low_voltage_apparatus-05-074--el-5389.js"); console.log(calculate({"operating_voltage":24,"rated_operational_current":3,"rated_thermal_current":10,"load_current":0.8,"lamp_power":1.2,"lamp_voltage":24,"lamp_count":1,"contact_resistance":50,"conductor_cross_section":1,"conductor_length":20,"ambient_temperature":40,"rated_electrical_life":100,"required_operations":60,"operation_frequency":300,"ip_rating":"IP65","utilization_category":"AC-15","environment_class":"dry_indoor"}, {"operating_voltage":"V","rated_operational_current":"A","rated_thermal_current":"A","load_current":"A","lamp_power":"W","lamp_voltage":"V","lamp_count":"1","contact_resistance":"mΩ","conductor_cross_section":"mm²","conductor_length":"m","ambient_temperature":"°C","rated_electrical_life":"万次","required_operations":"万次","operation_frequency":"次/h"}));'

# 单个算子（Python）
python -c "import runpy; m=runpy.run_path('src/e2-low_voltage_apparatus-05-074--el-5389.py'); print(m['calculate']({'operating_voltage': 24, 'rated_operational_current': 3, 'rated_thermal_current': 10, 'load_current': 0.8, 'lamp_power': 1.2, 'lamp_voltage': 24, 'lamp_count': 1, 'contact_resistance': 50, 'conductor_cross_section': 1, 'conductor_length': 20, 'ambient_temperature': 40, 'rated_electrical_life': 100, 'required_operations': 60, 'operation_frequency': 300, 'ip_rating': 'IP65', 'utilization_category': 'AC-15', 'environment_class': 'dry_indoor'}, {'operating_voltage': 'V', 'rated_operational_current': 'A', 'rated_thermal_current': 'A', 'load_current': 'A', 'lamp_power': 'W', 'lamp_voltage': 'V', 'lamp_count': '1', 'contact_resistance': 'mΩ', 'conductor_cross_section': 'mm²', 'conductor_length': 'm', 'ambient_temperature': '°C', 'rated_electrical_life': '万次', 'required_operations': '万次', 'operation_frequency': '次/h'}))"
```

## 引用与 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 许可证

MIT © TRANSCEND DATA LLC. 详见 LICENSE。

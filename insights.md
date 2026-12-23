# 0 → 0.667: One LA38-11D Push-Button, Four Seasonal Cases, a 66.7-Point Safety-Margin Gap

> [English](#english) | [简体中文](#简体中文) · [https://www.supercalculator.top/insights/el-06-season-la38-11d-safety-margin-4-cases](https://www.supercalculator.top/insights/el-06-season-la38-11d-safety-margin-4-cases)

## English

**Four reproducible parameter sets, ten calculation steps: the winter case trips the warning threshold while summer and extreme cases both cap out at 0.667.**

> **Key takeaway**: Same model, same load, same environment class — change only the operating voltage and rated operational current, and the overall safety margin jumps from 0 to 0.667. The winter/low-temperature case is the only one that falls below the threshold.

## The one-line result

One **LA38-11D illuminated push-button (24 V, GB/T 14048.5 control circuit apparatus)** run across four seasonal cases produces an overall safety margin of **0 → 0.333 → 0.667 → 0.667**. The winter/low-temperature case is the only one that trips the warning threshold; summer and extreme cases both hit the ceiling.

## Four cases, one staircase

| Case | Operating voltage | Rated operational current | IP rating | Overall safety margin | Status |
| --- | --- | --- | --- | --- | --- |
| Winter / low temperature | 154 V | 25.507 A | IP40 | **0** | Warning |
| Transition-season baseline | 403 V | 43.006 A | IP54 | 0.333 | Safe |
| Summer / high temperature | 702 V | 64.004 A | IP65 | 0.667 | Safe |
| Extreme temperature | 950 V | 81.502 A | IP67 | 0.667 | Safe |

All four runs complete the same 10-step chain with load current 0.8 A, lamp power 1.2 W, lamp voltage 24 V, contact resistance 50 mΩ, conductor 1 mm² × 20 m, and environment class dry_indoor held constant.

## Three findings that matter

**1. Winter is the only zero-margin case.** At 154 V and 25.507 A the margin collapses to 0 and threshold index 1 fires. That is a deliberate verdict from the decision logic, not numerical noise.

**2. Summer is exactly twice the baseline.** 0.333 → 0.667 is a precise 2.0× relationship, which tells you the metric responds monotonically to electrical stress.

**3. The metric is quantized in thirds.** The three observed values are 0/3, 1/3 and 2/3 — the overall safety margin is a **graded verdict**, not a continuous function. The headline "0 to 0.667" is really a two-step jump across a three-level scale.

## Extreme-case boundary reference

The **extreme temperature case (950 V / 81.502 A / IP67) is an extreme-condition boundary reference**. Its 0.667 margin is identical to the summer case, which means the indicator saturates at the top end. Do not use this row as a normal selection range — it exists to verify that the model behaves stably at the stress boundary.

## A methodological caveat you should not skip

`ambient_temperature` is fixed at **40 °C in all four cases**. The "season" axis here is therefore driven by `operating_voltage` and `rated_operational_current` — it is a **proxy for seasonal load swings expressed as electrical stress**, not a direct temperature sweep. Reading this as "margin rises X per 10 °C" would be wrong.

## Reproduce it yourself

Open the [GB/T 14048.5 control circuit apparatus and push-button indicator calculator](https://www.supercalculator.top/calc/e2-low_voltage_apparatus-05-074--el-5389) and enter the table above case by case to regenerate all four results. If your project also involves fire-alarm loops, cross-check loop capacity with the [fire alarm loop load calculator](https://www.supercalculator.top/calc/el-06-028--el-1218).

## Bottom line

A zero margin in winter does not mean the button failed — it means **the headroom between electrical stress and the decision threshold was fully consumed**. The correct engineering action is to re-verify the lower operating-voltage limit and rated operational current before the cold season, not to replace parts after the alarm appears.

## FAQ

### Why does the winter case return a safety margin of exactly 0?

That case uses the lowest electrical stress in the set (154 V, 25.507 A). After the full 10-step chain, the overall safety margin resolves to 0 and threshold index 1 is triggered, so the status is flagged as warning. It is a deliberate verdict, not a rounding artifact.

### What is the relationship between 0.333 and 0.667?

It is exactly 2.0×. The transition-season baseline is 0.333333 and the summer case is 0.666667, corresponding to the 1/3 and 2/3 levels of a graded scale rather than a continuous output.

### Can the 0.667 from the extreme case be used for normal selection?

No. 950 V, 81.502 A and IP67 form an extreme-condition boundary reference. Its margin equals the summer case, showing the indicator saturates at the high end. It validates model stability at the stress boundary, not a normal operating range.

### Does this data actually measure the effect of temperature?

Not directly. Ambient temperature is fixed at 40 °C across all four cases; the seasonal axis is driven by operating voltage and rated operational current. To study temperature itself you would need to sweep ambient_temperature separately.

---

## 简体中文

**4 组可复现参数、10 步计算链路：冬季工况直接触发告警阈值，夏季与极端工况双双封顶 0.667。**

> **核心结论**：同一型号、同一负载、同一环境等级，仅改变运行电压与额定工作电流，整体安全裕度就从 0 跳到 0.667——冬季/低温工况是四组中唯一跌破阈值的组别。

## 一句话结论

同一只 **LA38-11D 带灯按钮（24 V，GB/T 14048.5 控制电路电器）**，在 4 组季节工况下跑出的整体安全裕度是 **0 → 0.333 → 0.667 → 0.667**。冬季/低温工况是唯一触发告警阈值的组别，夏季与极端气温工况则同时封顶。

## 四组工况，一条阶梯曲线

| 工况 | 运行电压 | 额定工作电流 | 防护等级 | 整体安全裕度 | 状态 |
| --- | --- | --- | --- | --- | --- |
| 冬季/低温工况 | 154 V | 25.507 A | IP40 | **0** | 告警 |
| 过渡季基准 | 403 V | 43.006 A | IP54 | 0.333 | 安全 |
| 夏季/高温工况 | 702 V | 64.004 A | IP65 | 0.667 | 安全 |
| 极端气温工况 | 950 V | 81.502 A | IP67 | 0.667 | 安全 |

四组均走完 10 步计算链路，负载电流 0.8 A、灯功率 1.2 W、灯电压 24 V、接触电阻 50 mΩ、导线 1 mm² × 20 m、环境等级 dry_indoor 全部保持一致。

## 三个关键发现

**1. 冬季工况是唯一的“零裕度”组。** 当运行电压降到 154 V、额定工作电流降到 25.507 A 时，整体安全裕度归零并触发第 1 号阈值。这不是数值噪声，而是判定逻辑明确给出的告警信号。

**2. 夏季工况恰好是过渡季的 2 倍。** 0.333 → 0.667 是精确的 2.0 倍关系，说明该指标对电气应力的响应是单调且可预期的。

**3. 指标呈 1/3 步进量化。** 0、0.333333、0.666667 三个取值分别对应 0/3、1/3、2/3，说明整体安全裕度是**分级判定**而非连续函数。所谓“0 到 0.667 的差异”，本质是跨了 2 个判定档位，而不是一条平滑曲线。

## 极端工况边界参考

**极端气温工况（950 V / 81.502 A / IP67）属于极端工况边界参考**，其 0.667 的裕度与夏季工况完全相同，说明该指标在高端已饱和。请勿把这一组当作常规选型区间使用——它只用于验证模型在压力边界上的行为是否稳定。

## 一个必须说清的方法论细节

四组工况的 `ambient_temperature` 均固定为 **40 °C**。因此本报告的“季节”轴实际由 `operating_voltage` 与 `rated_operational_current` 驱动，是**季节负载波动在电气应力上的代理变量**，而非环境温度的直接扫描。把结论直接读成“温度每升高 10 °C 裕度涨多少”是不成立的。

## 怎么复现

打开 [GB/T 14048.5 控制电路电器与按钮指示灯规格计算器](https://www.supercalculator.top/zh-cn/calc/e2-low_voltage_apparatus-05-074--el-5389)，按上表逐组填入参数即可复现全部 4 个结果。若你的项目还涉及消防联动回路，可配合 [火灾自动报警 · 回路负荷计算器](https://www.supercalculator.top/zh-cn/calc/el-06-028--el-1218) 交叉校核回路侧的承载能力。

## 结论

冬季/低温工况的 0 裕度不是“按钮坏了”，而是**电气应力与判定阈值之间的余量被吃干净了**。工程上的正确动作是：在低温季前复核运行电压下限与额定工作电流的匹配，而不是等到告警出现再换件。

## 常见问题

### 为什么冬季/低温工况的整体安全裕度是 0？

该组运行电压为 154 V、额定工作电流为 25.507 A，是四组中电气应力最低的一组，计算链路走完 10 步后整体安全裕度归零并触发第 1 号阈值，状态被标记为告警。这是判定逻辑给出的明确信号，不是舍入误差。

### 0.333 和 0.667 之间是什么关系？

是精确的 2.0 倍关系。过渡季基准为 0.333333，夏季/高温工况为 0.666667，两者分别对应 1/3 与 2/3 两个判定档位，说明该指标是分级量化而非连续输出。

### 极端气温工况的 0.667 能当作常规选型依据吗？

不能。950 V、81.502 A、IP67 属于极端工况边界参考，其裕度与夏季工况相同，说明指标在高端已饱和。它只用于验证模型在压力边界上的稳定性，不代表常规运行区间。

### 这组数据真的反映了温度的影响吗？

不完全是。四组工况的环境温度均固定为 40 °C，季节轴实际由运行电压与额定工作电流驱动，属于季节负载波动的电气代理变量。若要研究温度本身，需要单独扫描 ambient_temperature。

---

Full report / 完整报告: [https://www.supercalculator.top/insights/el-06-season-la38-11d-safety-margin-4-cases](https://www.supercalculator.top/insights/el-06-season-la38-11d-safety-margin-4-cases)

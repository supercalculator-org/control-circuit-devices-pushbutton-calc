/* eslint-disable */
// Auto-exported from items_workspaces/EL-5389.json -> implementation.js_code
// Calculator EL-5389 | slug e2-low_voltage_apparatus-05-074--el-5389 | https://www.supercalculator.top/calc/e2-low_voltage_apparatus-05-074--el-5389
// Standard ref: EXT2-GBT140485
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const inp = (inputs && typeof inputs === 'object') ? inputs : {};
  const un = (units && typeof units === 'object') ? units : {};
  const G = 1e-12;
  const r6 = function (v) { return Math.round(v * 1000000) / 1000000; };
  const num = function (v, d) { const n = Number(v); return isFinite(n) ? n : d; };
  const pick = function (k, d) { return num(inp[k], d); };
  const conv = function (k, d, fmap, fdef) {
    const raw = pick(k, d);
    let f = (fdef === undefined) ? 1 : fdef;
    const uk = un[k];
    if (uk !== undefined && uk !== null && fmap && fmap[uk] !== undefined) { f = fmap[uk]; }
    return raw * f;
  };
  const sel = function (k, d, allowed) {
    const v = inp[k];
    if (typeof v === 'string' && allowed.indexOf(v) >= 0) { return v; }
    return d;
  };
  const FC = { A: 1, mA: 0.001, kA: 1000 };
  const FV = { V: 1, kV: 1000, mV: 0.001 };
  const FP = { W: 1, mW: 0.001, kW: 1000 };
  const FR = { 'mΩ': 1, 'Ω': 1000, 'kΩ': 1000000 };
  const FA = { 'mm²': 1, 'cm²': 100, 'in²': 645.16 };
  const FL = { m: 1, ft: 0.3048, mm: 0.001, in: 0.0254 };
  const FT = { '°C': 1 };
  const FN = { '万次': 1, '次': 0.0001 };
  const FF = { '次/h': 1 };
  const FU = { '1': 1 };
  const U = conv('operating_voltage', 24, FV);
  const Ie = conv('rated_operational_current', 3, FC);
  const Ith = conv('rated_thermal_current', 10, FC);
  const Iload = conv('load_current', 0.8, FC);
  const Plamp = conv('lamp_power', 1.2, FP);
  const Ulamp = conv('lamp_voltage', 24, FV);
  const nLamp = conv('lamp_count', 1, FU);
  const RmO = conv('contact_resistance', 50, FR);
  const S = conv('conductor_cross_section', 1.0, FA);
  const L = conv('conductor_length', 20, FL);
  const Tamb = conv('ambient_temperature', 40, FT);
  const Nrated = conv('rated_electrical_life', 100, FN);
  const Nreq = conv('required_operations', 60, FN);
  const freq = conv('operation_frequency', 300, FF);
  const ip = sel('ip_rating', 'IP65', ['IP40', 'IP54', 'IP65', 'IP67']);
  const cat = sel('utilization_category', 'AC-15', ['AC-15', 'AC-14', 'DC-13', 'DC-12']);
  const env = sel('environment_class', 'dry_indoor', ['dry_indoor', 'dusty', 'wet', 'corrosive']);
  const Ue = Math.max(U, 1e-6);
  const IeS = Math.max(Ie, G);
  const IthS = Math.max(Ith, G);
  const UlS = Math.max(Ulamp, G);
  const SS = Math.max(S, G);
  const LS = Math.max(L, 0);
  const nL = Math.max(0, Math.min(nLamp, 16));
  const steps = [];
  steps.push({ step_no: 1, key: 'normalized_inputs', formula: 'X_SI = X_value * unit_factor', substituted: 'Ue=' + r6(Ue) + 'V Ie=' + r6(IeS) + 'A Ith=' + r6(IthS) + 'A S=' + r6(SS) + 'mm2 L=' + r6(LS) + 'm', value: r6(SS), unit: 'mm2' });
  const IlampEach = Plamp / UlS;
  steps.push({ step_no: 2, key: 'lamp_current_a', formula: 'I_lamp_each = P_lamp / U_lamp', substituted: r6(Plamp) + ' / ' + r6(UlS), value: r6(IlampEach), unit: 'A' });
  const Ilamp = IlampEach * nL;
  const Itotal = Iload + Ilamp;
  steps.push({ step_no: 3, key: 'total_load_current_a', formula: 'I_total = I_load + n * I_lamp_each', substituted: r6(Iload) + ' + ' + r6(nL) + ' * ' + r6(IlampEach), value: r6(Itotal), unit: 'A' });
  const kI = Itotal / IeS;
  steps.push({ step_no: 4, key: 'current_load_factor', formula: 'k = I_total / Ie', substituted: r6(Itotal) + ' / ' + r6(IeS), value: r6(kI), unit: '1' });
  const kTh = Itotal / IthS;
  const Rc = Math.max(RmO, 0) / 1000;
  const Pcontact = Itotal * Itotal * Rc;
  steps.push({ step_no: 5, key: 'contact_power_w', formula: 'P_c = I_total^2 * Rc', substituted: r6(Itotal) + '^2 * ' + r6(Rc), value: r6(Pcontact), unit: 'W' });
  const dT = 60 * kTh * kTh;
  const Tterm = Tamb + dT;
  steps.push({ step_no: 6, key: 'terminal_temp_rise_k', formula: 'dT = 60 * (I_total / Ith)^2', substituted: '60 * (' + r6(Itotal) + ' / ' + r6(IthS) + ')^2', value: r6(dT), unit: 'K' });
  const Tcu = Math.min(Math.max(Tterm, -30), 160);
  const rhoT = 0.0175 * (1 + 0.00393 * (Tcu - 20));
  const dU = 2 * rhoT * LS * Itotal / SS;
  const dUpct = dU / Ue * 100;
  steps.push({ step_no: 7, key: 'voltage_drop_percent', formula: 'dU% = 2 * rho(T) * L * I_total / S / Ue * 100', substituted: '2 * ' + r6(rhoT) + ' * ' + r6(LS) + ' * ' + r6(Itotal) + ' / ' + r6(SS), value: r6(dUpct), unit: '%' });
  const nExp = (cat === 'AC-15' || cat === 'AC-14') ? 3.0 : ((cat === 'DC-13') ? 2.5 : 2.0);
  let Ne = Nrated;
  if (Itotal > IeS) { Ne = Nrated * Math.pow(IeS / Itotal, nExp); }
  const lifeMargin = Ne / Math.max(Nreq, G);
  steps.push({ step_no: 8, key: 'life_margin_ratio', formula: 'N_e = N_r * (Ie / I_total)^n', substituted: r6(Nrated) + ' * (' + r6(IeS) + ' / ' + r6(Itotal) + ')^' + nExp, value: r6(Ne), unit: '万次' });
  const ipCapMap = { 'IP40': 1, 'IP54': 2, 'IP65': 3, 'IP67': 4 };
  const envMap = { dry_indoor: 1, dusty: 2, wet: 3, corrosive: 4 };
  const ipIdx = ipCapMap[ip] - envMap[env];
  steps.push({ step_no: 9, key: 'ip_adequacy_index', formula: 'ip_index = C_ip - R_env', substituted: ipCapMap[ip] + ' - ' + envMap[env], value: ipIdx, unit: '1' });
  const fRatio = freq / 1200;
  const mCur = 1 - kI;
  const mTmp = (60 - dT) / 60;
  const mVol = (10 - dUpct) / 10;
  const mLif = lifeMargin - 1;
  const mIp = ipIdx / 3;
  const mFrq = 1 - fRatio;
  let overall = Math.min(mCur, mTmp, mVol, mLif, mIp, mFrq);
  overall = Math.max(Math.min(overall, 1), -1);
  const ovr = r6(overall);
  steps.push({ step_no: 10, key: 'overall_safety_margin', formula: 'M = min(m_I, m_T, m_U, m_N, m_IP, m_f)', substituted: 'min(' + r6(mCur) + ', ' + r6(mTmp) + ', ' + r6(mVol) + ', ' + r6(mLif) + ', ' + r6(mIp) + ', ' + r6(mFrq) + ')', value: ovr, unit: '1' });
  let status = 'safe';
  let tidx = 0;
  if (ovr < 0 || kI > 1.25 || dUpct > 15) { status = 'critical'; tidx = 2; }
  else if (ovr <= 0.25) { status = 'warning'; tidx = 1; }
  return {
    outputs: {
      lamp_current_a: r6(Ilamp),
      total_load_current_a: r6(Itotal),
      current_load_factor: r6(kI),
      contact_power_w: r6(Pcontact),
      terminal_temp_rise_k: r6(dT),
      terminal_temperature_c: r6(Tterm),
      voltage_drop_v: r6(dU),
      voltage_drop_percent: r6(dUpct),
      derated_electrical_life_10k: r6(Ne),
      life_margin_ratio: r6(lifeMargin),
      ip_adequacy_index: ipIdx,
      overall_safety_margin: ovr
    },
    steps: steps,
    status: status,
    triggered_threshold_index: tidx
  };
}


module.exports = { calculate };

/* eslint-disable */
// Auto-exported from items_workspaces/EL-1218.json -> implementation.js_code
// Calculator EL-1218 | slug el-06-028--el-1218 | https://www.supercalculator.top/calc/el-06-028--el-1218
// Standard ref: REF-EL-06
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const inp = inputs || {};
  const u = units || {};

  const toNum = (v, d) => {
    const n = typeof v === 'number' ? v : parseFloat(v);
    return Number.isFinite(n) ? n : d;
  };

  const CURRENT_FACTORS = { 'mA': 1.0, 'A': 1000.0, 'uA': 0.001, 'μA': 0.001 };
  const AREA_FACTORS = { 'm2': 1.0, 'm²': 1.0, 'ft2': 0.09290304, 'ft²': 0.09290304, 'cm2': 0.0001, 'cm²': 0.0001 };
  const VOLTAGE_FACTORS = { 'V': 1.0, 'mV': 0.001, 'kV': 1000.0 };

  const pick = (map, key, fallback) => {
    if (Object.prototype.hasOwnProperty.call(map, key)) return map[key];
    return fallback;
  };

  const N_raw = toNum(inp.detector_count, 80);
  const phi_raw = toNum(inp.detector_current, 0.5);
  const phi_unit = u.detector_current || 'mA';
  const phi = phi_raw * pick(CURRENT_FACTORS, phi_unit, 1.0);

  const UF_raw = toNum(inp.utilization_factor, 0.8);
  const MF_raw = toNum(inp.margin_factor, 1.2);

  const ir_raw = toNum(inp.loop_rated_current, 500);
  const ir_unit = u.loop_rated_current || 'mA';
  const iRated = ir_raw * pick(CURRENT_FACTORS, ir_unit, 1.0);

  const v_raw = toNum(inp.loop_voltage, 24);
  const v_unit = u.loop_voltage || 'V';
  const V = v_raw * pick(VOLTAGE_FACTORS, v_unit, 1.0);

  const a_raw = toNum(inp.protected_area, 500);
  const a_unit = u.protected_area || 'm²';
  const A = a_raw * pick(AREA_FACTORS, a_unit, 1.0);

  const N = Math.max(0, N_raw);
  const phiS = Math.max(0, phi);
  const UFs = Math.min(1, Math.max(0, UF_raw));
  const MFs = Math.max(1, MF_raw);
  const iRatedS = Math.max(1e-9, iRated);
  const VS = Math.max(0, V);
  const AS = Math.max(1e-9, A);

  const loopLoadCurrent = N * phiS * UFs * MFs;
  const loadRatio = (loopLoadCurrent / iRatedS) * 100;
  const loopPower = (loopLoadCurrent / 1000) * VS;
  const lpd = loopPower / AS;
  const currentDensity = loopLoadCurrent / AS;
  const maxDetectors = phiS > 0 ? Math.floor(iRatedS / (phiS * UFs * MFs)) : 0;
  const spareCapacity = Math.max(0, maxDetectors - N);

  let status = 'safe';
  let idx = 0;
  if (loadRatio > 100) { status = 'critical'; idx = 2; }
  else if (loadRatio > 80) { status = 'warning'; idx = 1; }

  const steps = [
    {
      step_no: 1,
      key: 'unit_normalization',
      formula: 'Φ_SI = Φ × k_Φ ; I_rated_SI = I_rated × k_I ; A_SI = A × k_A',
      substituted: 'Φ=' + phi_raw + phi_unit + '→' + phi.toFixed(4) + 'mA ; I_rated=' + ir_raw + ir_unit + '→' + iRated.toFixed(4) + 'mA ; A=' + a_raw + a_unit + '→' + A.toFixed(4) + 'm²',
      value: phi,
      unit: 'mA'
    },
    {
      step_no: 2,
      key: 'loop_load_current',
      formula: 'I_load = N × Φ × UF × MF',
      substituted: N + ' × ' + phiS.toFixed(4) + ' × ' + UFs.toFixed(3) + ' × ' + MFs.toFixed(3),
      value: loopLoadCurrent,
      unit: 'mA'
    },
    {
      step_no: 3,
      key: 'load_ratio',
      formula: 'η = I_load / I_rated × 100%',
      substituted: loopLoadCurrent.toFixed(4) + ' / ' + iRatedS.toFixed(4) + ' × 100',
      value: loadRatio,
      unit: '%'
    },
    {
      step_no: 4,
      key: 'loop_power',
      formula: 'P = I_load × U / 1000',
      substituted: loopLoadCurrent.toFixed(4) + ' × ' + VS.toFixed(3) + ' / 1000',
      value: loopPower,
      unit: 'W'
    },
    {
      step_no: 5,
      key: 'lpd',
      formula: 'LPD = P / A',
      substituted: loopPower.toFixed(6) + ' / ' + AS.toFixed(4),
      value: lpd,
      unit: 'W/m²'
    },
    {
      step_no: 6,
      key: 'current_density',
      formula: 'E = I_load / A',
      substituted: loopLoadCurrent.toFixed(4) + ' / ' + AS.toFixed(4),
      value: currentDensity,
      unit: 'mA/m²'
    },
    {
      step_no: 7,
      key: 'max_detectors',
      formula: 'N_max = floor(I_rated / (Φ × UF × MF))',
      substituted: 'floor(' + iRatedS.toFixed(4) + ' / (' + phiS.toFixed(4) + ' × ' + UFs.toFixed(3) + ' × ' + MFs.toFixed(3) + '))',
      value: maxDetectors,
      unit: '只'
    },
    {
      step_no: 8,
      key: 'spare_capacity',
      formula: 'N_spare = max(0, N_max − N)',
      substituted: 'max(0, ' + maxDetectors + ' − ' + N + ')',
      value: spareCapacity,
      unit: '只'
    }
  ];

  return {
    outputs: {
      loop_load_current: Number(loopLoadCurrent.toFixed(4)),
      load_ratio: Number(loadRatio.toFixed(3)),
      loop_power: Number(loopPower.toFixed(4)),
      lpd: Number(lpd.toFixed(6)),
      current_density: Number(currentDensity.toFixed(6)),
      max_detectors: maxDetectors,
      spare_capacity: spareCapacity
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}

module.exports = { calculate };

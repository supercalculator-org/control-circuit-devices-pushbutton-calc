# Auto-exported from items_workspaces/EL-1218.json -> implementation.python_code
# Calculator EL-1218 | slug el-06-028--el-1218 | https://www.supercalculator.top/calc/el-06-028--el-1218
# Standard ref: REF-EL-06
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    inp = inputs or {}
    u = units or {}

    def to_num(v, d):
        try:
            n = float(v)
            return n if math.isfinite(n) else d
        except (TypeError, ValueError):
            return d

    CURRENT_FACTORS = {'mA': 1.0, 'A': 1000.0, 'uA': 0.001, 'μA': 0.001}
    AREA_FACTORS = {'m2': 1.0, 'm²': 1.0, 'ft2': 0.09290304, 'ft²': 0.09290304, 'cm2': 0.0001, 'cm²': 0.0001}
    VOLTAGE_FACTORS = {'V': 1.0, 'mV': 0.001, 'kV': 1000.0}

    def pick(m, k, fb):
        return m[k] if k in m else fb

    N_raw = to_num(inp.get('detector_count', 80), 80)
    phi_raw = to_num(inp.get('detector_current', 0.5), 0.5)
    phi_unit = u.get('detector_current', 'mA') or 'mA'
    phi = phi_raw * pick(CURRENT_FACTORS, phi_unit, 1.0)

    UF_raw = to_num(inp.get('utilization_factor', 0.8), 0.8)
    MF_raw = to_num(inp.get('margin_factor', 1.2), 1.2)

    ir_raw = to_num(inp.get('loop_rated_current', 500), 500)
    ir_unit = u.get('loop_rated_current', 'mA') or 'mA'
    iRated = ir_raw * pick(CURRENT_FACTORS, ir_unit, 1.0)

    v_raw = to_num(inp.get('loop_voltage', 24), 24)
    v_unit = u.get('loop_voltage', 'V') or 'V'
    V = v_raw * pick(VOLTAGE_FACTORS, v_unit, 1.0)

    a_raw = to_num(inp.get('protected_area', 500), 500)
    a_unit = u.get('protected_area', 'm²') or 'm²'
    A = a_raw * pick(AREA_FACTORS, a_unit, 1.0)

    N = max(0.0, N_raw)
    phiS = max(0.0, phi)
    UFs = min(1.0, max(0.0, UF_raw))
    MFs = max(1.0, MF_raw)
    iRatedS = max(1e-9, iRated)
    VS = max(0.0, V)
    AS = max(1e-9, A)

    loopLoadCurrent = N * phiS * UFs * MFs
    loadRatio = (loopLoadCurrent / iRatedS) * 100.0
    loopPower = (loopLoadCurrent / 1000.0) * VS
    lpd = loopPower / AS
    currentDensity = loopLoadCurrent / AS
    maxDetectors = int(math.floor(iRatedS / (phiS * UFs * MFs))) if phiS > 0 else 0
    spareCapacity = max(0, maxDetectors - int(N))

    status = 'safe'
    idx = 0
    if loadRatio > 100:
        status = 'critical'
        idx = 2
    elif loadRatio > 80:
        status = 'warning'
        idx = 1

    steps = [
        {
            'step_no': 1,
            'key': 'unit_normalization',
            'formula': 'Φ_SI = Φ × k_Φ ; I_rated_SI = I_rated × k_I ; A_SI = A × k_A',
            'substituted': 'Φ=' + str(phi_raw) + phi_unit + '→' + format(phi, '.4f') + 'mA ; I_rated=' + str(ir_raw) + ir_unit + '→' + format(iRated, '.4f') + 'mA ; A=' + str(a_raw) + a_unit + '→' + format(A, '.4f') + 'm²',
            'value': phi,
            'unit': 'mA'
        },
        {
            'step_no': 2,
            'key': 'loop_load_current',
            'formula': 'I_load = N × Φ × UF × MF',
            'substituted': str(N) + ' × ' + format(phiS, '.4f') + ' × ' + format(UFs, '.3f') + ' × ' + format(MFs, '.3f'),
            'value': loopLoadCurrent,
            'unit': 'mA'
        },
        {
            'step_no': 3,
            'key': 'load_ratio',
            'formula': 'η = I_load / I_rated × 100%',
            'substituted': format(loopLoadCurrent, '.4f') + ' / ' + format(iRatedS, '.4f') + ' × 100',
            'value': loadRatio,
            'unit': '%'
        },
        {
            'step_no': 4,
            'key': 'loop_power',
            'formula': 'P = I_load × U / 1000',
            'substituted': format(loopLoadCurrent, '.4f') + ' × ' + format(VS, '.3f') + ' / 1000',
            'value': loopPower,
            'unit': 'W'
        },
        {
            'step_no': 5,
            'key': 'lpd',
            'formula': 'LPD = P / A',
            'substituted': format(loopPower, '.6f') + ' / ' + format(AS, '.4f'),
            'value': lpd,
            'unit': 'W/m²'
        },
        {
            'step_no': 6,
            'key': 'current_density',
            'formula': 'E = I_load / A',
            'substituted': format(loopLoadCurrent, '.4f') + ' / ' + format(AS, '.4f'),
            'value': currentDensity,
            'unit': 'mA/m²'
        },
        {
            'step_no': 7,
            'key': 'max_detectors',
            'formula': 'N_max = floor(I_rated / (Φ × UF × MF))',
            'substituted': 'floor(' + format(iRatedS, '.4f') + ' / (' + format(phiS, '.4f') + ' × ' + format(UFs, '.3f') + ' × ' + format(MFs, '.3f') + '))',
            'value': maxDetectors,
            'unit': '只'
        },
        {
            'step_no': 8,
            'key': 'spare_capacity',
            'formula': 'N_spare = max(0, N_max − N)',
            'substituted': 'max(0, ' + str(maxDetectors) + ' − ' + str(int(N)) + ')',
            'value': spareCapacity,
            'unit': '只'
        }
    ]

    return {
        'outputs': {
            'loop_load_current': round(loopLoadCurrent, 4),
            'load_ratio': round(loadRatio, 3),
            'loop_power': round(loopPower, 4),
            'lpd': round(lpd, 6),
            'current_density': round(currentDensity, 6),
            'max_detectors': maxDetectors,
            'spare_capacity': spareCapacity
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': idx
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'detector_count': 80, 'detector_current': 0.5, 'utilization_factor': 0.8, 'margin_factor': 1.2, 'loop_rated_current': 500, 'loop_voltage': 24, 'protected_area': 500}, {'detector_count': '只', 'detector_current': 'mA', 'utilization_factor': 'empty', 'margin_factor': 'empty', 'loop_rated_current': 'mA', 'loop_voltage': 'V', 'protected_area': 'm²'}), ensure_ascii=False, indent=2))

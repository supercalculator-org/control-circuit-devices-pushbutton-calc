# Auto-exported from items_workspaces/EL-5389.json -> implementation.python_code
# Calculator EL-5389 | slug e2-low_voltage_apparatus-05-074--el-5389 | https://www.supercalculator.top/calc/e2-low_voltage_apparatus-05-074--el-5389
# Standard ref: EXT2-GBT140485
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math


def calculate(inputs: dict, units: dict) -> dict:
    inp = inputs if isinstance(inputs, dict) else {}
    un = units if isinstance(units, dict) else {}
    G = 1e-12

    def num(v, d):
        try:
            n = float(v)
        except (TypeError, ValueError):
            return d
        if math.isnan(n) or math.isinf(n):
            return d
        return n

    def pick(k, d):
        return num(inp.get(k, d), d)

    def conv(k, d, fmap, fdef=1.0):
        raw = pick(k, d)
        f = fdef
        uk = un.get(k)
        if uk is not None and isinstance(fmap, dict) and uk in fmap:
            f = fmap[uk]
        return raw * f

    def sel(k, d, allowed):
        v = inp.get(k)
        if isinstance(v, str) and v in allowed:
            return v
        return d

    def r6(v):
        return math.floor(v * 1000000.0 + 0.5) / 1000000.0

    FC = {'A': 1.0, 'mA': 0.001, 'kA': 1000.0}
    FV = {'V': 1.0, 'kV': 1000.0, 'mV': 0.001}
    FP = {'W': 1.0, 'mW': 0.001, 'kW': 1000.0}
    FR = {'mΩ': 1.0, 'Ω': 1000.0, 'kΩ': 1000000.0}
    FA = {'mm²': 1.0, 'cm²': 100.0, 'in²': 645.16}
    FL = {'m': 1.0, 'ft': 0.3048, 'mm': 0.001, 'in': 0.0254}
    FT = {'°C': 1.0}
    FN = {'万次': 1.0, '次': 0.0001}
    FF = {'次/h': 1.0}
    FU = {'1': 1.0}

    U = conv('operating_voltage', 24.0, FV)
    Ie = conv('rated_operational_current', 3.0, FC)
    Ith = conv('rated_thermal_current', 10.0, FC)
    Iload = conv('load_current', 0.8, FC)
    Plamp = conv('lamp_power', 1.2, FP)
    Ulamp = conv('lamp_voltage', 24.0, FV)
    nLamp = conv('lamp_count', 1.0, FU)
    RmO = conv('contact_resistance', 50.0, FR)
    S = conv('conductor_cross_section', 1.0, FA)
    L = conv('conductor_length', 20.0, FL)
    Tamb = conv('ambient_temperature', 40.0, FT)
    Nrated = conv('rated_electrical_life', 100.0, FN)
    Nreq = conv('required_operations', 60.0, FN)
    freq = conv('operation_frequency', 300.0, FF)
    ip = sel('ip_rating', 'IP65', ['IP40', 'IP54', 'IP65', 'IP67'])
    cat = sel('utilization_category', 'AC-15', ['AC-15', 'AC-14', 'DC-13', 'DC-12'])
    env = sel('environment_class', 'dry_indoor', ['dry_indoor', 'dusty', 'wet', 'corrosive'])

    Ue = max(U, 1e-06)
    IeS = max(Ie, G)
    IthS = max(Ith, G)
    UlS = max(Ulamp, G)
    SS = max(S, G)
    LS = max(L, 0.0)
    nL = max(0.0, min(nLamp, 16.0))

    steps = []
    steps.append({
        'step_no': 1,
        'key': 'normalized_inputs',
        'formula': 'X_SI = X_value * unit_factor',
        'substituted': 'Ue=' + str(r6(Ue)) + 'V Ie=' + str(r6(IeS)) + 'A Ith=' + str(r6(IthS)) + 'A S=' + str(r6(SS)) + 'mm2 L=' + str(r6(LS)) + 'm',
        'value': r6(SS),
        'unit': 'mm2'
    })

    IlampEach = Plamp / UlS
    steps.append({
        'step_no': 2,
        'key': 'lamp_current_a',
        'formula': 'I_lamp_each = P_lamp / U_lamp',
        'substituted': str(r6(Plamp)) + ' / ' + str(r6(UlS)),
        'value': r6(IlampEach),
        'unit': 'A'
    })

    Ilamp = IlampEach * nL
    Itotal = Iload + Ilamp
    steps.append({
        'step_no': 3,
        'key': 'total_load_current_a',
        'formula': 'I_total = I_load + n * I_lamp_each',
        'substituted': str(r6(Iload)) + ' + ' + str(r6(nL)) + ' * ' + str(r6(IlampEach)),
        'value': r6(Itotal),
        'unit': 'A'
    })

    kI = Itotal / IeS
    steps.append({
        'step_no': 4,
        'key': 'current_load_factor',
        'formula': 'k = I_total / Ie',
        'substituted': str(r6(Itotal)) + ' / ' + str(r6(IeS)),
        'value': r6(kI),
        'unit': '1'
    })

    kTh = Itotal / IthS
    Rc = max(RmO, 0.0) / 1000.0
    Pcontact = Itotal * Itotal * Rc
    steps.append({
        'step_no': 5,
        'key': 'contact_power_w',
        'formula': 'P_c = I_total^2 * Rc',
        'substituted': str(r6(Itotal)) + '^2 * ' + str(r6(Rc)),
        'value': r6(Pcontact),
        'unit': 'W'
    })

    dT = 60.0 * kTh * kTh
    Tterm = Tamb + dT
    steps.append({
        'step_no': 6,
        'key': 'terminal_temp_rise_k',
        'formula': 'dT = 60 * (I_total / Ith)^2',
        'substituted': '60 * (' + str(r6(Itotal)) + ' / ' + str(r6(IthS)) + ')^2',
        'value': r6(dT),
        'unit': 'K'
    })

    Tcu = min(max(Tterm, -30.0), 160.0)
    rhoT = 0.0175 * (1.0 + 0.00393 * (Tcu - 20.0))
    dU = 2.0 * rhoT * LS * Itotal / SS
    dUpct = dU / Ue * 100.0
    steps.append({
        'step_no': 7,
        'key': 'voltage_drop_percent',
        'formula': 'dU% = 2 * rho(T) * L * I_total / S / Ue * 100',
        'substituted': '2 * ' + str(r6(rhoT)) + ' * ' + str(r6(LS)) + ' * ' + str(r6(Itotal)) + ' / ' + str(r6(SS)),
        'value': r6(dUpct),
        'unit': '%'
    })

    if cat == 'AC-15' or cat == 'AC-14':
        nExp = 3.0
    elif cat == 'DC-13':
        nExp = 2.5
    else:
        nExp = 2.0

    Ne = Nrated
    if Itotal > IeS:
        Ne = Nrated * math.pow(IeS / Itotal, nExp)
    lifeMargin = Ne / max(Nreq, G)
    steps.append({
        'step_no': 8,
        'key': 'life_margin_ratio',
        'formula': 'N_e = N_r * (Ie / I_total)^n',
        'substituted': str(r6(Nrated)) + ' * (' + str(r6(IeS)) + ' / ' + str(r6(Itotal)) + ')^' + str(nExp),
        'value': r6(Ne),
        'unit': '万次'
    })

    ipCapMap = {'IP40': 1, 'IP54': 2, 'IP65': 3, 'IP67': 4}
    envMap = {'dry_indoor': 1, 'dusty': 2, 'wet': 3, 'corrosive': 4}
    ipIdx = ipCapMap[ip] - envMap[env]
    steps.append({
        'step_no': 9,
        'key': 'ip_adequacy_index',
        'formula': 'ip_index = C_ip - R_env',
        'substituted': str(ipCapMap[ip]) + ' - ' + str(envMap[env]),
        'value': ipIdx,
        'unit': '1'
    })

    fRatio = freq / 1200.0
    mCur = 1.0 - kI
    mTmp = (60.0 - dT) / 60.0
    mVol = (10.0 - dUpct) / 10.0
    mLif = lifeMargin - 1.0
    mIp = ipIdx / 3.0
    mFrq = 1.0 - fRatio

    overall = min(mCur, mTmp, mVol, mLif, mIp, mFrq)
    overall = max(min(overall, 1.0), -1.0)
    ovr = r6(overall)
    steps.append({
        'step_no': 10,
        'key': 'overall_safety_margin',
        'formula': 'M = min(m_I, m_T, m_U, m_N, m_IP, m_f)',
        'substituted': 'min(' + str(r6(mCur)) + ', ' + str(r6(mTmp)) + ', ' + str(r6(mVol)) + ', ' + str(r6(mLif)) + ', ' + str(r6(mIp)) + ', ' + str(r6(mFrq)) + ')',
        'value': ovr,
        'unit': '1'
    })

    status = 'safe'
    tidx = 0
    if ovr < 0 or kI > 1.25 or dUpct > 15.0:
        status = 'critical'
        tidx = 2
    elif ovr <= 0.25:
        status = 'warning'
        tidx = 1

    return {
        'outputs': {
            'lamp_current_a': r6(Ilamp),
            'total_load_current_a': r6(Itotal),
            'current_load_factor': r6(kI),
            'contact_power_w': r6(Pcontact),
            'terminal_temp_rise_k': r6(dT),
            'terminal_temperature_c': r6(Tterm),
            'voltage_drop_v': r6(dU),
            'voltage_drop_percent': r6(dUpct),
            'derated_electrical_life_10k': r6(Ne),
            'life_margin_ratio': r6(lifeMargin),
            'ip_adequacy_index': ipIdx,
            'overall_safety_margin': ovr
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': tidx
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'operating_voltage': 24, 'rated_operational_current': 3, 'rated_thermal_current': 10, 'load_current': 0.8, 'lamp_power': 1.2, 'lamp_voltage': 24, 'lamp_count': 1, 'contact_resistance': 50, 'conductor_cross_section': 1, 'conductor_length': 20, 'ambient_temperature': 40, 'rated_electrical_life': 100, 'required_operations': 60, 'operation_frequency': 300, 'ip_rating': 'IP65', 'utilization_category': 'AC-15', 'environment_class': 'dry_indoor'}, {'operating_voltage': 'V', 'rated_operational_current': 'A', 'rated_thermal_current': 'A', 'load_current': 'A', 'lamp_power': 'W', 'lamp_voltage': 'V', 'lamp_count': '1', 'contact_resistance': 'mΩ', 'conductor_cross_section': 'mm²', 'conductor_length': 'm', 'ambient_temperature': '°C', 'rated_electrical_life': '万次', 'required_operations': '万次', 'operation_frequency': '次/h'}), ensure_ascii=False, indent=2))

# Level 5 (Cidade Inteligente): districts, fleets, energy with day/night solar + batteries, traffic, happiness.
import sys, math
CPS = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5

def sun(h):
    h %= 24
    return max(0, math.sin(math.pi * (h - 6) / 12)) if 6 <= h <= 18 else 0

def run():
    s = dict(L=0.0, M=3e10, bat=0.0, hap=60.0); d = 1; n = dict(car=0, drone=0, solar=0, wind=1, batt=0, fus=0, hub=1, park=0, ia=0, app=0, grid=0, pay=0)
    t = 0; log = []; mil = 0; MIL = [(4, 1e10), (8, 5e10), (12, 1.5e11)]; blackout_h = 0; est = 30
    C = dict(car=(2e9, 1.05), drone=(1e9, 1.05), solar=(1.5e9, 1.06), wind=(4e9, 1.08), batt=(2e9, 1.06), fus=(1e11, 1.3), hub=(3e9, 1.15), park=(5e9, 1.25))
    LC = dict(ia=(5e8, 1.15), app=(3e8, 1.2), grid=(1e9, 1.25), pay=(2e9, 1.18))
    while t < 5 * 3600:
        h = 8 + t
        demand = (d * 1.0 + n['car'] * 1.0 + n['drone'] * .4) * (.92 ** n['grid'])
        supply = n['solar'] * 3 * sun(h) + n['wind'] * 1.2 + n['fus'] * 15
        cap = n['batt'] * 12
        bal = supply - demand
        if bal >= 0: s['bat'] = min(cap, s['bat'] + bal); black = False
        else:
            if s['bat'] >= -bal: s['bat'] += bal; black = False
            else: s['bat'] = 0; black = True
        jam = max(0, n['car'] - (4 * d + 3 * n['ia']))
        target = min(100, 55 + 3 * min(n['app'], 10) + 4 * n['park'] - 3 * jam - (25 if black else 0))
        s['hap'] += (target - s['hap']) * .08
        hf = .5 + s['hap'] / 100
        rev = (n['car'] * 8e8 + n['drone'] * 3e8 + d * 4e8) * (1.1 ** n['pay']) * hf * (.5 if black else 1)
        lps = n['hub'] * 1e6 + (1 + est) * 5 * (1 + CPS * .6)
        s['L'] += lps; s['M'] += rev / 24; t += 1
        if black: blackout_h += 1
        if mil < len(MIL) and d >= MIL[mil][0]: s['M'] += MIL[mil][1]; log.append((t // 24, 'MIL', d)); mil += 1
        if d >= 16 and s['hap'] >= 85: return t, s, d, n, log, blackout_h
        # lines purchases
        for k in ['ia', 'app', 'grid', 'pay']:
            c = LC[k][0] * LC[k][1] ** n[k]
            if k == 'app' and n[k] >= 10: continue
            if k == 'ia' and jam == 0 and n['ia'] * 3 > n['car'] - 4 * d + 2: continue
            if s['L'] >= c: s['L'] -= c; n[k] += 1
        # money purchases (priority: energy safety, then districts/fleets)
        bought = True
        while bought:
            bought = False
            night_need = (d * 1.0 + n['car'] * 1.0 + n['drone'] * .4) * (.92 ** n['grid']) * 12 - n['wind'] * 1.2 * 12 - n['fus'] * 15 * 12
            day_need = (d * 1.0 + n['car'] * 1.0 + n['drone'] * .4) * (.92 ** n['grid']) - n['wind'] * 1.2 - n['fus'] * 15
            def cost(k): return C[k][0] * C[k][1] ** n[k]
            if day_need * 24 > n['solar'] * 3 * 7.64 and s['M'] >= cost('solar'): s['M'] -= cost('solar'); n['solar'] += 1; bought = True; continue
            if night_need > n['batt'] * 12 and s['M'] >= cost('batt'): s['M'] -= cost('batt'); n['batt'] += 1; bought = True; continue
            if d >= 8 and n['fus'] < 3 and s['M'] >= cost('fus') * 1.2: s['M'] -= cost('fus'); n['fus'] += 1; bought = True; continue
            dc = 5e9 * 1.3 ** (d - 1)
            if n['car'] >= 4 * d and n['drone'] >= 4 * d and d < 16 and s['M'] >= dc: s['M'] -= dc; d += 1; bought = True; log.append((t // 24, 'd', d)); continue
            if n['car'] < 4 * d and s['M'] >= cost('car') * 1.3: s['M'] -= cost('car'); n['car'] += 1; bought = True; continue
            if n['drone'] < 4 * d and s['M'] >= cost('drone') * 1.3: s['M'] -= cost('drone'); n['drone'] += 1; bought = True; continue
            if n['park'] < d and s['M'] >= cost('park') * 2: s['M'] -= cost('park'); n['park'] += 1; bought = True; continue
            if s['M'] >= cost('hub') * 3: s['M'] -= cost('hub'); n['hub'] += 1; bought = True; continue
    return t, s, d, n, log, blackout_h

t, s, d, n, log, bh = run()
print(f'cps={CPS}: {t/60:.1f} min, day {t//24}, districts {d}, hap {s["hap"]:.0f}, blackout hours {bh}')
print(n)
print(log)

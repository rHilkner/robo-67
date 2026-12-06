# Level 4 (Big Tech) economy: campus buildings with levels, acquisitions, reputation, market cap goal.
import sys, random
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
CPS = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5
AG = (float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (1e8, 1.15, 5e4)
GOAL = 1e12; WORLD = 8e9

BLD = {  # base cost, level mult 4x; upkeep/day per level
 'eng': dict(c=5e8, up=5e6), 'dc': dict(c=4e8, up=4e6), 'mkt': dict(c=8e8, up=8e6), 'atd': dict(c=6e8, up=5e6),
 'ia': dict(c=3e9, up=2e7), 'pr': dict(c=1e9, up=6e6), 'parque': dict(c=2e9, up=5e6),
}
K=float(__import__('os').environ.get('K','1'))
MON = {'voz': dict(c=2e6, g=1.10, a=.005*K), 'nuvem': dict(c=2e7, g=1.12, a=.03*K), 'oculos': dict(c=2e8, g=1.14, a=.15*K)}
GRO = {'msg': dict(c=1.5e6, g=1.10, u=5e6), 'so': dict(c=1.5e7, g=1.12, u=3e7), 'pag': dict(c=1.5e8, g=1.14, u=1.5e8)}
ACQ = [(2e9, 'lines', 1.3), (5e9, 'arpu', 1.1), (1e10, 'acq', 1.15), (2e10, 'churn', .8), (4e10, 'cap', 1.5), (8e10, 'lines', 1.5), (1.5e11, 'arpu', 1.2), (3e11, 'rep', 15)]
MIL = [(2.5e11, 5e9), (5e11, 1.5e10)]

def run():
    s = dict(L=0.0, M=3e9, U=1e9, rep=70.0); lv = {k: 0 for k in BLD}; lv['eng'] = 1; lv['dc'] = 1
    n = {k: 0 for k in list(MON) + list(GRO)}; n['ag'] = 0; acq = []; t = 0; log = []; mil = 0; est = 25
    while t < 4 * 3600:
        park = 1 + .1 * lv['parque']
        lm = 1.0; am = 1.0; cm = 1.0; capm = 1.0; arm = 1.0; repb = 0
        for c, k, m in acq:
            if k == 'lines': lm *= m
            if k == 'arpu': arm *= m
            if k == 'acq': am *= m
            if k == 'churn': cm *= m
            if k == 'cap': capm *= m
            if k == 'rep': repb += m
        lps = lv['eng'] * 2e4 * park * lm * (1.5 ** lv['ia']) + n['ag'] * AG[2] * (1 + .03 * est) + (1 + est) * 4 * (1 + CPS * .6)
        cap = (1.2e9 + lv['dc'] * 1.5e9) * capm
        over = s['U'] > cap
        repf = .5 + s['rep'] / 100
        acqd = (lv['mkt'] * 2e7 * park + sum(GRO[k]['u'] * n[k] for k in GRO)) * am * repf * max(0, 1 - s['U'] / WORLD)
        churn = .01 * (.8 ** lv['atd']) * cm * (1.5 - s['rep'] / 100) * (3 if over else 1)
        arpu = (.05*K + sum(MON[k]['a'] * n[k] for k in MON)) * arm
        rev = s['U'] * arpu * (.7 if over else 1)
        V = rev * 365 * 4 * repf
        s['L'] += lps; s['M'] += rev / 24; s['U'] += (acqd - churn * s['U']) / 24; t += 1
        reptarget = min(100, 60 + 8 * lv['pr'] + repb)
        s['rep'] += (reptarget - s['rep']) * .01
        if t % 70 == 0:  # crisis: pay ~0.5 day revenue to keep rep, else -15
            costc = rev * .5
            if s['M'] > costc * 3: s['M'] -= costc; s['rep'] -= 3
            else: s['rep'] -= 15
        if t % 24 == 0:
            s['M'] -= sum(BLD[k]['up'] * lv[k] for k in BLD) + n['ag'] * AG[0] * .01; s['M'] = max(0, s['M'])
        if mil < len(MIL) and V >= MIL[mil][0]: s['M'] += MIL[mil][1]; log.append((t // 24, 'MIL', MIL[mil][0])); mil += 1
        if V >= GOAL: return t, s, lv, n, acq, log
        while True:
            best = None; life = min(60, 1 / churn)
            for k, p in MON.items():
                c = p['c'] * p['g'] ** n[k]; v = s['U'] * p['a'] * arm / c
                if best is None or v > best[0]: best = (v, k, c)
            for k, p in GRO.items():
                c = p['c'] * p['g'] ** n[k]; v = p['u'] * life * arpu * .5 * max(0, 1 - s['U'] / WORLD) / c
                if best is None or v > best[0]: best = (v, k, c)
            if best and s['L'] >= best[2]: s['L'] -= best[2]; n[best[1]] += 1
            else: break
        bought = True
        while bought:
            bought = False
            if s['U'] > cap * .85 and lv['dc'] < 3:
                c = BLD['dc']['c'] * 4 ** lv['dc']
                if s['M'] >= c: s['M'] -= c; lv['dc'] += 1; bought = True; log.append((t // 24, 'dc', lv['dc'])); continue
            for k in ['eng', 'mkt', 'atd', 'pr', 'ia', 'parque', 'dc']:
                if lv[k] >= 3: continue
                c = BLD[k]['c'] * 4 ** lv[k]
                if s['M'] >= c * 1.5: s['M'] -= c; lv[k] += 1; bought = True; log.append((t // 24, k, lv[k]))
            ca = AG[0] * AG[1] ** n['ag']
            if s['M'] >= ca * 2 and s['M'] > 0: s['M'] -= ca; n['ag'] += 1; bought = True; continue
            if len(acq) < len(ACQ) and s['M'] >= ACQ[len(acq)][0] * 1.3:
                s['M'] -= ACQ[len(acq)][0]; acq.append(ACQ[len(acq)]); bought = True; log.append((t // 24, 'ACQ', len(acq)))
    return t, s, lv, n, acq, log

t, s, lv, n, acq, log = run()
print(f'cps={CPS}: {t/60:.1f} min, day {t//24}, rep {s["rep"]:.0f}, U {s["U"]:.3g}')
print(lv, n, len(acq))
print(log)

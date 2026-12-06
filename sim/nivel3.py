# Level 3 (A Sede) economy: users, ARPU, churn, data-center capacity. 1 tick = 1 game hour = 1 s.
import sys
CPS = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5
EST = int(sys.argv[2]) if len(sys.argv) > 2 else 20
GOAL = 1e9

MON = {  # lines cost, growth, +ARPU
 'pro':  dict(c=40e3,  g=1.10, a=0.01, need=lambda s: True),
 'emp':  dict(c=400e3, g=1.12, a=0.08, need=lambda s: s['pro'] >= 5),
 'ads':  dict(c=4e6,   g=1.14, a=0.6,  need=lambda s: s['emp'] >= 3),
}
GRO = {  # lines cost, growth, +users/day
 'ind':  dict(c=30e3,  g=1.10, u=20e3,  need=lambda s: True),
 'intl': dict(c=300e3, g=1.12, u=200e3, need=lambda s: s['ind'] >= 5),
 'sup_app': dict(c=3e6, g=1.14, u=2e6,  need=lambda s: s['intl'] >= 3),
}
SQ = {  # hire $, growth, salary/day, dept
 'eng': dict(c=1e6,   g=1.12, sal=20e3),
 'mkt': dict(c=1.5e6, g=1.12, sal=30e3),
 'sup': dict(c=1e6,   g=1.14, sal=15e3),
 'ven': dict(c=3e6,   g=1.15, sal=40e3),
}
FLOOR_BASE = {'eng': 0, 'mkt': 5e6, 'sup': 8e6, 'ven': 15e6}
UPG = [('refeitorio', 20e6, 'all', 1.15), ('monitores', 10e6, 'eng', 1.5), ('crm', 25e6, 'ven', 1.5), ('chatbot', 30e6, 'churn', .7),
       ('cdn', 50e6, 'cap', 2), ('academia', 60e6, 'all', 1.15), ('ferramentas', 80e6, 'eng', 2), ('diretoria', 150e6, 'all', 1.25),
       ('dcproprio', 5e8, 'cap', 3), ('satelites', 1.5e9, 'acq', 2), ('recomendacao', 4e9, 'churn', .5)]
MIL = [(10e6, 20e6), (100e6, 200e6)]

def run():
    s = dict(L=0.0, M=20e6, U=1e6, **{k: 0 for k in MON}, **{k: 0 for k in GRO}, **{k: 0 for k in SQ})
    floors = {'eng': 1, 'mkt': 0, 'sup': 0, 'ven': 0}; racks = 1; agents = 0; adsn = 0
    up = set(); t = 0; log = []; mil = 0; nfloors = 1
    while t < 4 * 3600:
        sm = 1.0
        for n, c, k, m in UPG:
            if n in up and k == 'all': sm *= m
        engm = sm * (1.5 if 'monitores' in up else 1) * (2 if 'ferramentas' in up else 1)
        cap = racks * 10e6 * (2 if 'cdn' in up else 1) * (3 if 'dcproprio' in up else 1)
        over = s['U'] > cap
        lps = s['eng'] * 400 * engm + agents * 150 * (1 + .03 * EST) + (1 + EST) * 3 * .6 + CPS * ((1 + EST) * 3 + 0) * .6
        acq = s['mkt'] * 50e3 * sm + sum(GRO[k]['u'] * s[k] for k in GRO) + adsn * 150e3
        acq *= 2 if 'satelites' in up else 1
        churn = .03 * (.85 ** s['sup']) * (.7 if 'chatbot' in up else 1) * (.5 if 'recomendacao' in up else 1) * (3 if over else 1)
        arpu = (.5 + sum(MON[k]['a'] * s[k] for k in MON)) * (1 + .08 * s['ven'] * (1.5 if 'crm' in up else 1))
        rev = s['U'] * arpu * (.7 if over else 1)
        s['L'] += lps; s['M'] += rev / 24; s['U'] += (acq - churn * s['U']) / 24; t += 1
        if t % 24 == 0:
            s['M'] -= sum(SQ[k]['sal'] * s[k] for k in SQ) + agents * 5e3
            s['M'] = max(0, s['M'])
        if mil < len(MIL) and s['U'] >= MIL[mil][0]: s['M'] += MIL[mil][1]; log.append((t // 24, 'MIL', MIL[mil][0])); mil += 1
        if s['U'] >= GOAL: return t, s, up, log, racks, floors
        # lines -> products (best value)
        while True:
            best = None; life = min(40, 1 / churn)
            for k, p in MON.items():
                if not p['need'](s): continue
                c = p['c'] * p['g'] ** s[k]; v = s['U'] * p['a'] / c
                if best is None or v > best[0]: best = (v, k, c)
            for k, p in GRO.items():
                if not p['need'](s): continue
                c = p['c'] * p['g'] ** s[k]; v = p['u'] * life * arpu * .5 / c
                if best is None or v > best[0]: best = (v, k, c)
            if best and s['L'] >= best[2]: s['L'] -= best[2]; s[best[1]] += 1
            else: break
        bought = True
        while bought:
            bought = False
            if s['U'] > cap * .8:
                c = 2e6 * 1.25 ** (racks - 1)
                if s['M'] >= c: s['M'] -= c; racks += 1; bought = True; continue
            for n, c, k, m in UPG:
                if n not in up and s['M'] >= c * 1.5: s['M'] -= c; up.add(n); bought = True; log.append((t // 24, n))
            for k in ['mkt', 'eng', 'sup', 'ven']:
                capq = floors[k] * 4
                if s[k] >= capq:
                    if floors[k] >= 2: continue
                    fc = (FLOOR_BASE[k] or 5e6) * (1 if floors[k] == 0 else 4)
                    if s['M'] >= fc: s['M'] -= fc; floors[k] += 1; nfloors += 1; bought = True; log.append((t // 24, 'floor', k))
                    continue
                c = SQ[k]['c'] * SQ[k]['g'] ** s[k]
                if s['M'] >= c + SQ[k]['sal'] * 3: s['M'] -= c; s[k] += 1; bought = True
            c = 5e6 * 1.12 ** adsn
            if s['M'] >= c * 1.5: s['M'] -= c; adsn += 1; bought = True
            c = 5e5 * 1.15 ** agents
            if s['M'] >= c * 3: s['M'] -= c; agents += 1; bought = True
    return t, s, up, log, racks, floors

t, s, up, log, racks, floors = run()
print(f'cps={CPS} est={EST}: {t/60:.1f} min, day {t//24}, racks {racks}, floors {floors}')
print({k: round(v) for k, v in s.items()})
print(log)

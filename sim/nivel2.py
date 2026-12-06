# Level 2 (startup office) economy draft. 1 tick = 1 game hour = 1 s.
import sys
CPS = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5
EST = int(sys.argv[2]) if len(sys.argv) > 2 else 8      # founder level carried from level 1
SEED_V, A_V, MULT = 10e6, 3e9, 5
SA_V=100e6
SB_V=1e9                        # valuation = perday*365*MULT

PROD = {
 'feature': dict(c=1500,    g=1.06, d=120,    need=lambda s: True),
 'b2b':     dict(c=20000,   g=1.09, d=1500,   need=lambda s: s['feature'] >= 5),
 'api':     dict(c=250000,  g=1.12, d=16000,  need=lambda s: s['b2b'] >= 3),
 'ia':      dict(c=3000000, g=1.15, d=180000, need=lambda s: s['api'] >= 3),
}
HUM = {  # hire $, growth, lines/s, salary/day
 'jr':  dict(c=2500,  g=1.15, lps=15,  sal=60,   need=lambda s: True),
 'pl':  dict(c=15000, g=1.2,  lps=80,  sal=250,  need=lambda s: s['jr'] >= 2),
 'sr':  dict(c=80000, g=1.25, lps=300, sal=1200, need=lambda s: s['pl'] >= 2),
}
AI = {
 'cl': dict(c=1000, g=1.15, lps=4,  rent=8,  need=lambda s: True),
 'cd': dict(c=20000, g=1.2, lps=50, rent=250, need=lambda s: s['cl'] >= 5),
}
UPG = [('wifi', 50000, 'prod', 1.5), ('monitores', 120000, 'hum', 1.5), ('licencas', 500000, 'ai', 2),
       ('ergo', 1000000, 'hum', 1.2), ('cicd', 2000000, 'none', 1), ('nuvem', 4000000, 'none', 1),
       ('lideranca', 10000000, 'hum', 1.25), ('gpu2', 40000000, 'ai', 3)]
EXP = [('convivencia', 30000, 0), ('sala', 300000, 4), ('remoto', 3000000, 3)]
PUPG = [('onboarding', 50000, 'feature', 10), ('anual', 500000, 'b2b', 5), ('docs', 5e6, 'api', 5), ('modelo', 6e7, 'ia', 3)]

def run():
    s = dict(L=0.0, M=50000.0, **{k: 0 for k in PROD}, **{k: 0 for k in HUM}, **{k: 0 for k in AI})
    up = set(); slots = 3; t = 0; log = []; seed = False
    while t < 3 * 3600:
        humans = sum(s[k] for k in HUM)
        morale = min(100, 70 + (35 if 'convivencia' in up else 8) + (10 if 'ergo' in up else 0) - 4 * humans + 20)  # perks approx
        mf = 0.4 + morale / 100
        hm = 1.0
        for n, c, kind, m in UPG:
            if n in up and kind == 'hum': hm *= m
        am = (1 + .03 * EST) * (2 if 'licencas' in up else 1) * (3 if 'gpu2' in up else 1) * 1.25
        pm = 1.5 if 'wifi' in up else 1
        lps = sum(HUM[k]['lps'] * s[k] for k in HUM) * hm * mf + sum(AI[k]['lps'] * s[k] for k in AI) * am
        founder = (1 + EST) * 2
        s['L'] += lps + founder * 0.6 + CPS * (founder + lps * .05) * 0.6
        per = sum(PROD[k]['d'] * s[k] * (2 if any(p[0] in up and p[2] == k for p in PUPG) else 1) for k in PROD) * pm * 1.1 * 0.9
        s['M'] += per / 24; t += 1
        if t % 24 == 0:
            s['M'] -= sum(HUM[k]['sal'] * s[k] for k in HUM) + sum(AI[k]['rent'] * s[k] for k in AI)
            s['M'] = max(0, s['M'])
        val = per * 365 * MULT
        if not seed and val >= SEED_V: seed = True; s['M'] += 5e5; log.append((t // 24, 'SEED'))
        if seed and 'A' not in up and val >= SA_V: up.add('A'); s['M'] += 5e6; log.append((t // 24, 'SERIE A'))
        if 'A' in up and 'B' not in up and val >= SB_V: up.add('B'); s['M'] += 3e7; log.append((t // 24, 'SERIE B'))
        if val >= A_V: return t, s, up, log
        while True:
            best = None
            for k, p in PROD.items():
                if not p['need'](s): continue
                c = p['c'] * p['g'] ** s[k]; r = p['d'] / c
                if best is None or r > best[0]: best = (r, k, c)
            if best and s['L'] >= best[2]: s['L'] -= best[2]; s[best[1]] += 1
            else: break
        bought = True
        while bought:
            bought = False
            for n, c, add in EXP:
                if n not in up and s['M'] >= c and (n != 'remoto' or 'sala' in up) and (humans >= slots - 1 or n == 'convivencia'):
                    s['M'] -= c; up.add(n); slots += add; bought = True; log.append((t // 24, n))
            for n, c, kind, m in UPG:
                if n not in up and s['M'] >= c * 1.3: s['M'] -= c; up.add(n); bought = True; log.append((t // 24, n))
            for n, c, k, need in PUPG:
                if n not in up and s[k] >= need and s['M'] >= c: s['M'] -= c; up.add(n); bought = True; log.append((t // 24, n))
            lineval = max(PROD[x]['d'] * pm / (PROD[x]['c'] * PROD[x]['g'] ** s[x]) for x in PROD if PROD[x]['need'](s))
            humans = sum(s[k] for k in HUM)
            for k in ['sr', 'pl', 'jr']:
                p = HUM[k]
                if not p['need'](s): continue
                if humans >= slots:
                    # replace a weaker one if affordable (fire jr/pl)
                    weaker = 'jr' if s['jr'] else ('pl' if s['pl'] and k == 'sr' else None)
                    if not weaker or k == 'jr': continue
                    c = p['c'] * p['g'] ** s[k]
                    if s['M'] >= c and p['lps'] > HUM[weaker]['lps'] * 3: s[weaker] -= 1; s['M'] -= c; s[k] += 1; humans = sum(s[q] for q in HUM); bought = True
                    continue
                c = p['c'] * p['g'] ** s[k]
                gain = p['lps'] * hm * mf * 24 * lineval * 3 - p['sal']
                if s['M'] >= c and gain > 0 and c / gain < 30: s['M'] -= c; s[k] += 1; humans += 1; bought = True
            for k, p in AI.items():
                if not p['need'](s): continue
                c = p['c'] * p['g'] ** s[k]
                gain = p['lps'] * am * 24 * lineval * 3 - p['rent']
                if s['M'] >= c and gain > 0 and c / gain < 30: s['M'] -= c; s[k] += 1; bought = True
    return t, s, up, log

t, s, up, log = run()
print(f'cps={CPS} est={EST}: {t/60:.1f} min, day {t//24}')
print({k: round(v) for k, v in s.items()})
print(log)

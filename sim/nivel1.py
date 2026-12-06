import sys
CPS = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5
GOAL = float(sys.argv[2]) if len(sys.argv) > 2 else 2e6
BUGLOSS = float(sys.argv[3]) if len(sys.argv) > 3 else 0.10  # avg revenue lost to bugs before QA

PROD = {
 'app':  dict(c=100,   g=1.07, d=10,    need=lambda s: True),
 'jogo': dict(c=1200,  g=1.09, d=120,   need=lambda s: s['app'] >= 5),
 'saas': dict(c=12000, g=1.11, d=1500,  need=lambda s: s['jogo'] >= 3),
 'rede': dict(c=150000, g=1.15, d=14000, need=lambda s: s['saas'] >= 3),
}
TEAM = {
 'claudinho': dict(c=40,   g=1.12, lps=1,  rent=2,  need=lambda s: True),
 'claudao':   dict(c=2500, g=1.17, lps=20, rent=50, need=lambda s: s['claudinho'] >= 5),
 'qa':        dict(c=300,  g=1.25, lps=0,  rent=5,  need=lambda s: s['app'] + s['jogo'] >= 8),
 'mkt':       dict(c=1500, g=1.3, lps=0,  rent=20, need=lambda s: s['jogo'] >= 1),
}
UPG = [('teclado', 50), ('cafe', 150), ('monitor', 500), ('fibra', 1500), ('testes', 2500), ('gpu', 4000),
       ('cadeira', 10000), ('viral', 25000), ('datacenter', 60000), ('super', 800000)]
PUPG = [('appstore', 600, 'app', 10), ('micro', 6000, 'jogo', 5), ('enterprise', 40000, 'saas', 5), ('algoritmo', 300000, 'rede', 3)]

def run():
    s = dict(L=0.0, M=0.0, **{k: 0 for k in PROD}, **{k: 0 for k in TEAM})
    up = set(); t = 0; log = []
    while t < 3 * 3600:
        click = (1 + ('teclado' in up)) * (2 if 'monitor' in up else 1) * (2 if 'cadeira' in up else 1)
        click *= 1 + 1 / 3   # energético: x3 one day out of three
        focus = 0.85 if 'cafe' in up else 0.65
        cmul = (2 if 'gpu' in up else 1) * (3 if 'datacenter' in up else 1) * (3 if 'super' in up else 1) * 1.25  # hackathon avg
        lps = sum(TEAM[k]['lps'] * s[k] for k in TEAM) * cmul
        s['L'] += CPS * click * focus + lps
        pm = (1.5 if 'fibra' in up else 1) * (2 if 'viral' in up else 1) * (1 + 0.05 * s['mkt']) * 1.1  # anúncio avg
        per = {k: PROD[k]['d'] * s[k] * (2 if any(p[0] in up and p[2] == k for p in PUPG) else 1) for k in PROD}
        loss = BUGLOSS * (0.5 if 'testes' in up else 1) / (1 + s['qa'])
        perday = sum(per.values()) * pm * (1 - loss)
        s['M'] += perday / 24; t += 1
        if t % 24 == 0:
            s['M'] = max(0, s['M'] - sum(TEAM[k]['rent'] * s[k] for k in TEAM))
        while True:
            best = None
            for k, p in PROD.items():
                if not p['need'](s): continue
                cost = p['c'] * p['g'] ** s[k]; r = p['d'] / cost
                if best is None or r > best[0]: best = (r, k, cost)
            if best and s['L'] >= best[2]: s['L'] -= best[2]; s[best[1]] += 1
            else: break
        if s['M'] >= GOAL: return t, s, up, log
        bought = True
        while bought:
            bought = False
            for n, c in UPG:
                if n not in up and s['M'] >= c: s['M'] -= c; up.add(n); bought = True; log.append((t // 24, n))
            for n, c, k, need in PUPG:
                if n not in up and s[k] >= need and s['M'] >= c: s['M'] -= c; up.add(n); bought = True; log.append((t // 24, n))
            lineval = max(PROD[x]['d'] * pm / (PROD[x]['c'] * PROD[x]['g'] ** s[x]) for x in PROD if PROD[x]['need'](s))
            for k, p in TEAM.items():
                if not p['need'](s): continue
                cost = p['c'] * p['g'] ** s[k]
                if k == 'mkt': gain = perday * 0.05 / pm - p['rent']
                elif k == 'qa': gain = perday * (loss - loss * (1 + s['qa']) / (2 + s['qa'])) - p['rent']
                else: gain = p['lps'] * cmul * 24 * lineval * 3 - p['rent']
                if s['M'] >= cost and gain > 0 and cost / gain < 8: s['M'] -= cost; s[k] += 1; bought = True
    return t, s, up, log

t, s, up, log = run()
print(f'cps={CPS} goal={GOAL:.0f}: {t/60:.1f} min, day {t//24}')
print({k: round(v) for k, v in s.items()})
print(log)

import math, sys
# economy draft; one tick = 1 game hour = 1 real second
CPS = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5   # avg clicks/s of the player
GOAL = float(sys.argv[2]) if len(sys.argv) > 2 else 250000

PROD = {  # lines cost, growth, $/day, unlock
 'app':  dict(c=100,   g=1.07, d=10,   unlock=lambda s: True),
 'jogo': dict(c=1200,  g=1.09, d=120,  unlock=lambda s: s['app'] >= 5),
 'saas': dict(c=12000, g=1.11, d=1500, unlock=lambda s: s['jogo'] >= 3),
}
TEAM = {  # $ cost, growth, lines/s, rent/day, unlock
 'claudinho': dict(c=40,   g=1.12, lps=1,  rent=2,  unlock=lambda s: True),
 'claudao':   dict(c=2500, g=1.15, lps=20, rent=50, unlock=lambda s: s['claudinho'] >= 5),
}
UPG = [  # name, $ cost, effect
 ('teclado', 50), ('cafe', 150), ('monitor', 500), ('fibra', 1500),
 ('gpu', 4000), ('cadeira', 10000), ('viral', 25000), ('datacenter', 60000),
]

def run():
    s = dict(L=0.0, M=0.0, app=0, jogo=0, saas=0, claudinho=0, claudao=0)
    up = set()
    t = 0
    log = []
    while t < 60 * 60 * 3:
        click = (1 + ('teclado' in up)) * (2 if 'monitor' in up else 1) * (2 if 'cadeira' in up else 1)
        focus = 0.85 if 'cafe' in up else 0.65   # share of time dev is at the desk while player clicks
        cmul = (2 if 'gpu' in up else 1) * (3 if 'datacenter' in up else 1)
        pmul = (1.5 if 'fibra' in up else 1) * (2 if 'viral' in up else 1)
        lps = sum(TEAM[k]['lps'] * s[k] for k in TEAM) * cmul
        s['L'] += CPS * click * focus + lps
        perday = sum(PROD[k]['d'] * s[k] for k in PROD) * pmul
        s['M'] += perday / 24
        t += 1
        if t % 24 == 0:
            rent = sum(TEAM[k]['rent'] * s[k] for k in TEAM)
            s['M'] -= rent
            if s['M'] < 0:
                s['M'] = 0
        # spend lines: best $/day per line
        while True:
            best = None
            for k, p in PROD.items():
                if not p['unlock'](s): continue
                cost = p['c'] * p['g'] ** s[k]
                r = p['d'] / cost
                if best is None or r > best[0]: best = (r, k, cost)
            if best and s['L'] >= best[2]:
                s['L'] -= best[2]; s[best[1]] += 1
            else: break
        # spend money
        if s['M'] >= GOAL:
            return t, s, up, log
        bought = True
        while bought:
            bought = False
            for n, c in UPG:
                if n not in up and s['M'] >= c:
                    s['M'] -= c; up.add(n); bought = True; log.append((t // 24, n))
            for k, p in TEAM.items():
                if not p['unlock'](s): continue
                cost = p['c'] * p['g'] ** s[k]
                # only hire if it pays back within ~6 days
                lineval = min(PROD[x]['d'] * pmul / (PROD[x]['c'] * PROD[x]['g'] ** s[x]) for x in PROD if PROD[x]['unlock'](s))
                gain = p['lps'] * cmul * 24 * lineval * 3 - p['rent']
                if s['M'] >= cost and gain > 0 and cost / gain < 8:
                    s['M'] -= cost; s[k] += 1; bought = True
    return t, s, up, log

t, s, up, log = run()
print(f'cps={CPS} goal={GOAL}: {t/60:.1f} min, day {t//24}')
print({k: (round(v) if isinstance(v, float) else v) for k, v in s.items()})
print(log)

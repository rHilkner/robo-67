# Level 6 (Estação Orbital): modules on a truss, solar wings, crew, debris/meteors, compute -> revenue.
import sys, random
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
CPS = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5
TAP = min(.85, .25 + CPS * .15)   # chance player catches a debris by tapping
P = dict(dc=(5e10, 1.15), truss=(1.5e11, 2.2), wing=(1.5e10, 1.12), hab=(3e10, 1.3), tur=(4e10, 1.3), lab=(3e10, 1.22))
LP = dict(comp=(2e11, 1.45), laser=(1e11, 1.35), nav=(1.5e11, 1.6), shield=(3e11, 1.6))
GOAL_PF = 800; FINAL = 2e14
MIL = [(100, 2e12), (400, 1e13)]

def run():
    s = dict(L=0.0, M=2e11); n = {k: 0 for k in list(P) + list(LP)}; n['dc'] = 1; n['wing'] = 1
    dmg = []  # list of repair-done hours for damaged DCs
    t = 0; mil = 0; log = []; est = 30; hits = 0; caught = 0
    while t < 5 * 3600:
        slots = 4 + 4 * n['truss']; used = n['dc'] + n['hab'] + n['tur'] + n['lab']
        dmg = [d for d in dmg if d > t]
        working = max(0, n['dc'] - len(dmg))
        power = n['wing'] * 5
        active = min(working, power / 2)
        need = (n['dc'] + 1) // 2; crew = 2 + 4 * n['hab']
        cf = min(1, .5 + .5 * crew / max(1, need))
        pf = active * 10 * 1.3 ** n['comp'] * cf
        rev = pf * 2e9 * 1.15 ** n['laser']
        lps = n['lab'] * 1.2e9 + (1 + est) * 2e5 * (1 + CPS * .6)
        s['L'] += lps; s['M'] += rev / 24; t += 1
        # debris
        mods = n['dc'] + n['hab'] + n['tur'] + n['lab']
        rate = (1 / 10) * .85 ** n['nav'] if mods >= 3 else 0
        k = (6 if t % 72 == 0 and mods >= 3 else 0) + (1 if random.random() < rate else 0)
        for _ in range(k):
            if random.random() < 1 - .7 ** n['tur'] or random.random() < TAP: caught += 1; continue
            if random.random() < .8 ** n['shield'] and n['dc'] > 0:
                hits += 1; dmg.append(t + 24 / (1 + n['hab']))
        if mil < len(MIL) and pf >= MIL[mil][0]: s['M'] += MIL[mil][1]; log.append((t // 24, 'MIL', MIL[mil][0])); mil += 1
        if pf >= GOAL_PF and s['M'] >= FINAL: return t, s, n, log, pf, hits, caught
        # lines purchases
        for kk in ['comp', 'laser', 'shield', 'nav']:
            c = LP[kk][0] * LP[kk][1] ** n[kk]
            if kk in ('nav', 'shield') and n[kk] >= 4: continue
            if s['L'] >= c: s['L'] -= c; n[kk] += 1
        if pf >= GOAL_PF: continue  # saving for final
        bought = True
        while bought:
            bought = False
            def cost(x): return P[x][0] * P[x][1] ** n[x]
            free = slots - (n['dc'] + n['hab'] + n['tur'] + n['lab'])
            if power / 2 < n['dc'] + 1 and n['wing'] < 2 + 2 * n['truss'] and s['M'] >= cost('wing'): s['M'] -= cost('wing'); n['wing'] += 1; bought = True; continue
            if free <= 0 and n['truss'] < 5:
                if s['M'] >= cost('truss'): s['M'] -= cost('truss'); n['truss'] += 1; bought = True; log.append((t // 24, 'truss', n['truss']))
                continue
            if free <= 0: break
            if crew < need + 1 and s['M'] >= cost('hab'): s['M'] -= cost('hab'); n['hab'] += 1; bought = True; continue
            if n['tur'] < n['dc'] // 4 and s['M'] >= cost('tur'): s['M'] -= cost('tur'); n['tur'] += 1; bought = True; continue
            if n['lab'] < n['dc'] // 2 and s['M'] >= cost('lab'): s['M'] -= cost('lab'); n['lab'] += 1; bought = True; continue
            if s['M'] >= cost('dc') * 1.2: s['M'] -= cost('dc'); n['dc'] += 1; bought = True; continue
    return t, s, n, log, pf, hits, caught

t, s, n, log, pf, hits, caught = run()
print(f'cps={CPS}: {t/60:.1f} min, day {t//24}, PF {pf:.0f}, hits {hits}, caught {caught}')
print(n); print(log)

# Level 7 (Colônia em Marte): energy -> oxygen -> colonists -> revenue; dust storms; dust devils; rovers.
import sys, random
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
CPS = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5
CATCH = min(.9, .3 + CPS * .15)
P_ = dict(dome=(1.5e12, 1.15), pad=(3e12, 1.5), gen=(1e12, 1.15), gh=(8e11, 1.15), solar=(5e11, 1.1), reac=(2e13, 1.4), mine=(2e12, 1.3), rover=(6e11, 1.12), dc=(1e12, 1.2))
LP = dict(ials=(5e12, 1.4), clean=(3e12, 1.6), log=(4e12, 1.45), market=(6e12, 1.35))
ARPC = 5e9; DOMECAP = 250; GOAL = 5000; FINAL = float(__import__('os').environ.get('F','5e15'))
MIL = [(500, 5e13), (2000, 2e14), (5000, 0)]

def run():
    s = dict(L=0.0, M=5e13, P=50.0, T=1000.0, dirty=0.0); n = {k: 0 for k in list(P_) + list(LP)}
    n.update(dome=1, gen=1, solar=2, pad=1)
    t = 0; log = []; mil = 0; est = 35; storm = 0; leave = 0
    while t < 5 * 3600:
        if t % 96 == 72: storm = 24
        st_ = storm > 0; storm = max(0, storm - 1)
        # dust devils dirty panels
        if random.random() < 1 / 12 and random.random() > CATCH: s['dirty'] = min(.6, s['dirty'] + .1)
        s['dirty'] = max(0, s['dirty'] - .01 * (1 + CPS * .3))
        solar = n['solar'] * 4 * ((.2 + .15 * n['clean']) if st_ else 1) * (1 - s['dirty'])
        sup = solar + n['reac'] * 20
        dem = n['dome'] + n['gen'] * 2 + n['gh'] + n['rover'] * .5 + n['dc'] * 2
        ef = min(1, sup / max(.1, dem))
        o2 = (n['gen'] * 60 + n['gh'] * 40) * ef * 1.15 ** n['ials']
        cap = n['dome'] * DOMECAP
        arr = n['pad'] * 30 / 24 * 1.25 ** n['log']
        if s['P'] < cap and o2 > s['P']: s['P'] = min(cap, s['P'] + arr)
        s['T'] = min(2000 + 500 * n['gen'], s['T'] + (o2 - s['P']))
        if s['T'] <= 0: s['T'] = 0; lv = (s['P'] - o2) * .1; s['P'] -= lv; leave += lv
        rev = (s['P'] * ARPC + n['rover'] * 3e11 * ef) * 1.15 ** n['market']
        lps = n['dc'] * 5e10 + (1 + est) * 2e7 * (1 + CPS * .6)
        s['L'] += lps; s['M'] += rev / 24; t += 1
        if mil < len(MIL) and s['P'] >= MIL[mil][0]: s['M'] += MIL[mil][1]; log.append((t // 24, 'MIL', MIL[mil][0])); mil += 1
        if s['P'] >= GOAL and s['M'] >= FINAL: return t, s, n, log, leave
        for k in ['ials', 'log', 'market', 'clean']:
            c = LP[k][0] * LP[k][1] ** n[k]
            if k == 'clean' and n[k] >= 4: continue
            if s['L'] >= c: s['L'] -= c; n[k] += 1
        if s['P'] >= GOAL: continue
        bought = True
        while bought:
            bought = False
            def cost(x): return P_[x][0] * P_[x][1] ** n[x]
            def buy(x):
                nonlocal bought
                if s['M'] >= cost(x): s['M'] -= cost(x); n[x] += 1; bought = True; return True
                return False
            dem2 = dem + 2
            if (n['solar'] * 4 * .5 + n['reac'] * 20) < dem2:
                if n['dome'] >= 6 and n['reac'] < n['dome'] // 4 and buy('reac'): continue
                if buy('solar'): continue
                break
            if o2 < s['P'] + 40:
                if buy('gen' if n['gen'] <= n['gh'] else 'gh'): continue
                break
            if s['P'] > cap * .8:
                if buy('dome'): continue
                break
            if arr * 24 < cap / 12 and buy('pad'): continue
            if n['rover'] < 2 * n['mine'] and s['M'] >= cost('rover') * 1.5 and buy('rover'): continue
            if n['rover'] >= 2 * n['mine'] and s['M'] >= cost('mine') * 2 and buy('mine'): continue
            if n['dc'] < n['dome'] // 2 and s['M'] >= cost('dc') * 1.5 and buy('dc'): continue
    return t, s, n, log, leave

t, s, n, log, leave = run()
print(f'cps={CPS}: {t/60:.1f} min, day {t//24}, P {s["P"]:.0f}, left {leave:.0f}')
print(n); print(log)

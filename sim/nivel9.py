# Level 9 (Laboratório do Tempo): commits to past eras multiply revenue (butterfly), cronitons, paradox glitches, collapse.
import sys, random, math
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
CPS = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5
CATCH = min(.92, .35 + CPS * .14)        # chance a glitch is tapped in time by the player
P_ = dict(office=(1e18, 1.16), reactor=(6e17, 1.2), lab=(8e17, 1.22), stab=(3e18, 1.45))
W = lambda e: 9 - e                        # weight: era 1 (Quarto) = 8, era 8 (Sol) = 1
MULT = lambda e: .06 * W(e)                # multiplier per commit
COMMIT_L = lambda e, c: 2.5e16 * W(e) * 1.55 ** c
COMMIT_C = lambda e, c: 20 * W(e) * 1.35 ** c
MIL = [(12, 2e19), (24, 1e20)]
GOAL_COMMITS = 36; FINAL = float(__import__('os').environ.get('F', '5e21'))

def run():
    s = dict(L=0.0, M=2e18, C=50.0, I=0.0); n = {k: 0 for k in P_}; n.update(office=1, reactor=1)
    c = [0] * 9; t = 0; mil = 0; log = []; est = 50; press = 0.0; glT = 10; collapses = 0
    while t < 6 * 3600:
        mult = math.prod(1 + MULT(e) * c[e] for e in range(1, 9))
        rev = n['office'] * 1e17 * mult
        lps = n['lab'] * 2e14 + (1 + est) * 5e11 * (1 + CPS * .6)
        s['L'] += lps; s['M'] += rev / 24; s['C'] += n['reactor'] * 25 / 24; t += 1
        # paradoxos: pressão cresce com commits ponderados e decai aos poucos
        press *= .985
        glT -= press / 15
        if glT <= 0:
            glT = 10
            for _ in range(1):
                if random.random() < 1 - .6 ** n['stab'] or random.random() < CATCH: continue
                s['I'] += 15
        s['I'] = max(0, s['I'] - .5)
        if s['I'] >= 100:
            s['I'] = 30; collapses += 1
            done = [e for e in range(1, 9) if c[e] > 0]
            for _ in range(2):
                if done: e = random.choice(done); c[e] -= 1
        tot = sum(c)
        if mil < len(MIL) and tot >= MIL[mil][0]: s['M'] += MIL[mil][1]; log.append((t // 24, 'MIL', MIL[mil][0])); mil += 1
        if tot >= GOAL_COMMITS and s['M'] >= FINAL: return t, s, n, c, log, collapses
        # commit: melhor razão ganho/custo em linhas
        best = None
        for e in range(1, 9):
            if s['C'] >= COMMIT_C(e, c[e]) and s['L'] >= COMMIT_L(e, c[e]):
                gain = MULT(e) / (1 + MULT(e) * c[e]) / COMMIT_L(e, c[e])
                if best is None or gain > best[0]: best = (gain, e)
        if best and s['I'] < 70:
            e = best[1]; s['L'] -= COMMIT_L(e, c[e]); s['C'] -= COMMIT_C(e, c[e]); c[e] += 1; press += 4 * W(e)
        if tot >= GOAL_COMMITS: continue
        bought = True
        while bought:
            bought = False
            def cost(x): return P_[x][0] * P_[x][1] ** n[x]
            def buy(x):
                nonlocal bought
                if s['M'] >= cost(x): s['M'] -= cost(x); n[x] += 1; bought = True; return True
                return False
            if press > 40 * (1 + n['stab']) and n['stab'] < 5 and buy('stab'): continue
            if n['reactor'] < 2 + n['lab'] // 2 and buy('reactor'): continue
            if n['lab'] <= n['office'] and buy('lab'): continue
            if buy('office'): continue
    return t, s, n, c, log, collapses

t, s, n, c, log, col = run()
print(f'cps={CPS}: {t/60:.1f} min, day {t//24}, commits {sum(c)} {c[1:]}, collapses {col}')
print(n); print(log)

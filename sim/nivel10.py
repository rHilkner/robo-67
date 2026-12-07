# Level 10 (O Multiverso): fork universes (v1), merge two of the same version into v+1 (2048-like), conflicts, slots.
import sys, random
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
CPS = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5
MERGE_RATE = .4 + CPS * .25          # manual merges per second the player does
SLOTS = [9, 12, 16, 20, 25]
FORK = lambda k: 1e21 * 1.017 ** k
EXP = lambda i: 3e22 * 6 ** i
P_ = dict(forker=(2e22, 1.5), lab=(1e22, 1.25))
LP = dict(comp=(5e19, 1.5), automerge=(8e19, 1.8), resolver=(1e20, 1.9))
VPROD = lambda v: 2e20 * 3 ** (v - 1)
MIL = [(5, 1e23), (8, 2e24)]
GOAL_V = 10; FINAL = float(__import__('os').environ.get('F', '2e26'))

def run():
    s = dict(L=0.0, M=5e21); n = {k: 0 for k in list(P_) + list(LP)}; exp = 0
    U = [1, 1]; conf = {}   # list of versions; conflicts: index->remaining hours
    forks = 2; t = 0; mil = 0; log = []; est = 60; mergeAcc = 0; forkAcc = 0; autoAcc = 0
    while t < 6 * 3600:
        prod = sum(VPROD(v) for i, v in enumerate(U) if i not in conf) * 1.25 ** n['comp']
        lps = n['lab'] * 4e16 + (1 + est) * 2e14 * (1 + CPS * .6)
        s['L'] += lps; s['M'] += prod / 24; t += 1
        for i in list(conf):
            conf[i] -= 1 * (1 + n['resolver']) + CPS * 2
            if conf[i] <= 0: del conf[i]
        slots = SLOTS[exp]
        # merges (manual + auto)
        mergeAcc += MERGE_RATE + n['automerge'] * .25
        while mergeAcc >= 1:
            mergeAcc -= 1
            vs = {}
            pair = None
            for i, v in enumerate(U):
                if i in conf: continue
                if v in vs: pair = (vs[v], i); break
                vs[v] = i
            if not pair: mergeAcc = 0; break
            a, b = pair; v = U[a]; U = [x for j, x in enumerate(U) if j not in (a, b)] + [v + 1]
            conf = {}  # simplify: indices shift; conflicts re-rolled below
            if random.random() < .2: conf[len(U) - 1] = 12
        top = max(U)
        if mil < len(MIL) and top >= MIL[mil][0]: s['M'] += MIL[mil][1]; log.append((t // 24, 'MIL', MIL[mil][0])); mil += 1
        if top >= GOAL_V and s['M'] >= FINAL: return t, s, n, U, log, forks, exp
        for k in ['comp', 'automerge', 'resolver']:
            c = LP[k][0] * LP[k][1] ** n[k]
            if k != 'comp' and n[k] >= 5: continue
            if s['L'] >= c: s['L'] -= c; n[k] += 1
        if top >= GOAL_V: continue
        # forker bots
        forkAcc += n['forker'] / 6
        while forkAcc >= 1 and len(U) < slots and s['M'] >= FORK(forks): forkAcc -= 1; s['M'] -= FORK(forks); U.append(1); forks += 1
        forkAcc = min(forkAcc, 3)
        bought = True
        while bought:
            bought = False
            def cost(x): return P_[x][0] * P_[x][1] ** n[x]
            if len(U) >= slots and exp < 4 and s['M'] >= EXP(exp): s['M'] -= EXP(exp); exp += 1; bought = True; log.append((t // 24, 'exp', SLOTS[exp])); continue
            if len(U) < slots and s['M'] >= FORK(forks): s['M'] -= FORK(forks); U.append(1); forks += 1; bought = True; continue
            if n['forker'] < 4 and s['M'] >= cost('forker') * 1.5: s['M'] -= cost('forker'); n['forker'] += 1; bought = True; continue
            if s['M'] >= cost('lab') * 2: s['M'] -= cost('lab'); n['lab'] += 1; bought = True; continue
    return t, s, n, U, log, forks, exp

t, s, n, U, log, forks, exp = run()
print(f'cps={CPS}: {t/60:.1f} min, day {t//24}, top v{max(U)}, forks {forks}, slots {SLOTS[exp]}, U {sorted(U)}')
print(n); print(log)

# Level 8 (Esfera de Dyson): rings of collectors around the Sun, Mercury mining (material), compute nodes, solar flares.
import sys, random
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
CPS = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5
CATCH = min(.9, .35 + CPS * .14)
RINGCAP = [12, 16, 20, 24, 28, 32, 36, 40]  # 208 total
P_ = dict(mine=(1e15, 1.18), node=(3e15, 1.2), lab=(2e15, 1.22), bot=(8e15, 1.5))
RING_COST = lambda r: 2e16 * 2.85 ** (r - 1)   # ring r (2..8)
COL_M = lambda n: 4e14 * 1.03 ** n           # money per collector
COL_MAT = 250
LP = dict(term=(1e15, 1.45), mkt=(1.5e15, 1.4), prev=(2e15, 1.7))
MIL = [(.25, 5e16), (.5, 2e17)]
FINAL = float(__import__('os').environ.get('F', '2e18'))

def run():
    s = dict(L=0.0, M=2e16, mat=0.0); n = {k: 0 for k in list(P_) + list(LP)}; n.update(mine=1, node=1)
    rings = 1; col = 4; t = 0; log = []; mil = 0; est = 40; lost = 0; flareT = 40
    while t < 6 * 3600:
        cap = sum(RINGCAP[:rings]); tot = sum(RINGCAP)
        E = col * 10 * 1.15 ** n['term']
        C = n['node'] * 60
        rev = min(E, C) * 2e14 * 1.15 ** n['mkt']
        lps = n['lab'] * 5e12 + (1 + est) * 1e9 * (1 + CPS * .6)
        s['L'] += lps; s['M'] += rev / 24; s['mat'] += n['mine'] * 120 / 24; t += 1
        # montadores: cada um monta 1 coletor por dia se houver material, vaga e dinheiro
        for _ in range(n['bot']):
            if random.random() < 1 / 24 and col < cap and s['mat'] >= COL_MAT and s['M'] >= COL_M(col): s['mat'] -= COL_MAT; s['M'] -= COL_M(col); col += 1
        flareT -= 1
        if flareT <= 0:
            flareT = 36 + random.random() * 24
            if random.random() > CATCH and random.random() > .2 * n['prev']:
                k = int(col * .12 * .75 ** n['prev']); col -= k; lost += k
        cov = col / tot
        if mil < len(MIL) and cov >= MIL[mil][0]: s['M'] += MIL[mil][1]; log.append((t // 24, 'MIL', MIL[mil][0])); mil += 1
        if col >= tot and s['M'] >= FINAL: return t, s, n, log, col, rings, lost
        for k in ['term', 'mkt', 'prev']:
            c = LP[k][0] * LP[k][1] ** n[k]
            if k == 'prev' and n[k] >= 4: continue
            if s['L'] >= c: s['L'] -= c; n[k] += 1
        if col >= tot: continue
        bought = True
        while bought:
            bought = False
            def cost(x): return P_[x][0] * P_[x][1] ** n[x]
            def buy(x):
                nonlocal bought
                if s['M'] >= cost(x): s['M'] -= cost(x); n[x] += 1; bought = True; return True
                return False
            if col >= cap and rings < 8:
                if s['M'] >= RING_COST(rings + 1): s['M'] -= RING_COST(rings + 1); rings += 1; bought = True; log.append((t // 24, 'ring', rings))
                break
            if C < E * 1.1 and buy('node'): continue
            if s['mat'] < COL_MAT * 2 and n['mine'] < 4 + rings * 2 and buy('mine'): continue
            if CPS > 0 and s['mat'] >= COL_MAT and s['M'] >= COL_M(col) and col < cap:
                s['mat'] -= COL_MAT; s['M'] -= COL_M(col); col += 1; bought = True; continue
            if n['bot'] < rings and s['M'] >= cost('bot') * 1.5 and buy('bot'): continue
            if n['lab'] < n['node'] // 2 and s['M'] >= cost('lab') * 1.5 and buy('lab'): continue
    return t, s, n, log, col, rings, lost

t, s, n, log, col, rings, lost = run()
print(f'cps={CPS}: {t/60:.1f} min, day {t//24}, col {col}, rings {rings}, lost {lost}')
print(n); print(log)

"""Find a tidy top-to-bottom order for the storylines. Run after changing titles, columns or storylines:
    g++ -O3 -march=native -o sa sa.cpp && g++ -O3 -march=native -o tiers tiers.cpp && python3 solve.py starwars"""
import importlib, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
name = sys.argv[1]; m = importlib.import_module(name)
L = list(m.LINES); COL = [c for _, c in m.COLUMNS]; col = {n: i for i, c in enumerate(COL) for n in c}
nodes = {l: m.LINES[l][2] for l in L}
titles = getattr(m, 'MAJOR', m.TITLES)      # stand-alone arcs aren't part of the line layout
assert sorted(col) == sorted(titles), set(titles) ^ set(col)
for l in L:
    x = [col[n] for n in nodes[l]]
    assert x == sorted(set(x)), f'{l}: titles must go left to right, one per column'
inp = [str(len(COL))]
for i, c in enumerate(COL):
    bl = [[99] + [k for k, l in enumerate(L) if n in nodes[l]] for n in c]
    used = {k for b in bl for k in b}
    bl += [[k] for k, l in enumerate(L) if k not in used and col[nodes[l][0]] < i < col[nodes[l][-1]]]
    inp += [str(len(bl))] + [f'{len(b)} ' + ' '.join(map(str, b)) for b in bl]
if hasattr(m, 'TIERS'):
    # Charts with rows: every title has a fixed height, so only the lines move.
    ty = {n: y for _, t, y in m.TIERS for n in t}; H = m.PAGE['height']
    inp = [f"{len(COL)} {len(L)} {m.PAGE['step']} {m.PAGE['gap']} 352 {m.PAGE.get('bottom', H-330)} {len(titles)}"]
    tall = lambda n: 236 if hasattr(m, 'EPISODES') and titles[n]['show'] != 'ext' else m.PAGE.get('card', (182, 273))[1]
    inp += [f'{col[n]} {ty[n]} {tall(n)/2+22} {tall(n)/2+108} {len(k)} ' + ' '.join(map(str, k)) for n in titles for k in [[k for k, l in enumerate(L) if n in nodes[l]]]]
s = '\n'.join(inp)
prog = './tiers' if hasattr(m, 'TIERS') else './sa'
run = lambda seed: subprocess.run([prog, str(seed), sys.argv[2] if len(sys.argv) > 2 else '6000000', str(m.PAGE.get('step', 16)), str(m.PAGE.get('gap', 30))], input=s, capture_output=True, text=True).stdout
with ThreadPoolExecutor() as ex: rs = sorted(ex.map(run, range(1, 17)), key=lambda r: float(r.split()[0]))
print([r.split('\n')[0] for r in rs][:4])
json.dump(rs, open(f'sol_{name}.json', 'w'))

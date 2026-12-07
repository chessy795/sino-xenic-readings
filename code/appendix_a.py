"""Appendix A: the MCPDict tables in the wide panel.  Run: python -I -X utf8 code/appendix_a.py"""
import os, sys, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from labels import LABEL
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = pickle.load(open(os.path.join(ROOT, 'work', 'readings_wide.pkl'), 'rb'))
O = ['## Appendix A. The 21 MCPDict tables in the wide panel', '', 'Selection rule (§2.1): for each Language Atlas of China (2nd ed.) subgroup absent from the Zihui, the published, non-island table with the highest coverage of the base set (at least 85%). Source titles as given in MCPDict.', '', '| variety | Atlas subgroup (MCPDict) | source |', '|---|---|---|']
for v, d in D['info'].items():
    O.append(f"| {LABEL.get(v, v)} ({v}) | {d['地圖集二分區']} | {d['字表來源']} |")
O += ['', 'Note. Jiangmen (Zilai) is listed in MCPDict with a published phonology and a native-speaker character table compiled from it. We kept it because its source list includes a published work, but it is the one composite table in the panel.']
open(os.path.join(ROOT, 'paper', 'appendix_a_sources.md'), 'w', encoding='utf8').write(chr(10).join(O) + chr(10))
print('appendix A written')

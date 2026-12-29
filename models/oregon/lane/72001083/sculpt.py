# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _oregon_builder import B, record, render, ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF = "72001083"; AZ = 95
# Evidence: Villard Hall 1885-86, brick w/ concrete finish, 115ft x 69ft,
# two stories above basement, principal long faces E/W (at right angles to
# Deady), corner towers (troncs des pyramides, sharp mansard), pseudo-rustication
# horizontal lines, arched 1st windows, 2nd windows 7 E/W in 1-3-1 rhythm w/
# central salient over main door+porches, 3 N/S, modillion cornice, balustrade.
# Photo: east facade, pale mansard towers, stone/brick walls.
# HELD: same GERS as 72001082 (Deady+Villard combined listing) - duplicate
# packet, modelled once, both refs in metadata; AND footprint 78.7x44.6m /
# 2740m2 is merged (University Theatre joined to west face per text + additions)
# vs nomination 35x21m - clearly not Villard alone. Historic block sculpted
# at east part of envelope; not publishable as sited.
# INDEP REVIEW (held stays held): photo mansards are pale/near-white
# truncated troncs, walls dark stone; render had dark pointed pyramids
b = B(REF, wall=(0.50,0.44,0.38), roof=(0.80,0.78,0.73), trim=(0.84,0.80,0.72), accent=(0.44,0.38,0.32))
b.colors["stone"] = (0.42,0.38,0.34)
CX, CY, SX, SY = 27.0, 8.0, 21.0, 35.0   # 69ft x 115ft historic block
setpts(b, rect(CX,CY,SX,SY))
b.walls(2.6, mat="stone")                 # basement
b.walls(11.0, 2.55, mat="wall")           # two stories, pseudo-rusticated
for z in (4.6, 6.6, 8.6): band(b, z, z+0.16, "trim", 0.06)   # horizontal lines
band(b, 10.55, 11.15, "trim", 0.22)       # modillion cornice
# mansard roof between corner towers
setpts(b, rect(CX,CY,SX-1.5,SY-1.5)); b.walls(13.1, 11.0, mat="roof")
hip_prism(b, CX,CY,SX-3.5,SY-3.5, 13.1, 15.2, over=0.3, ridge_frac=0.55)
# corner towers w/ sharp pyramidal mansard caps + oeil-de-boeuf (text/photo)
for dx in (-1,1):
    for dy in (-1,1):
        x, y = CX+dx*(SX/2-1.6), CY+dy*(SY/2-1.6)
        b.box("wall", x, y, 0, 13.4, 4.4, 4.4)
        # truncated mansard frustum (tronc), not a pointed pyramid
        lo=[(x-2.3,y-2.3),(x+2.3,y-2.3),(x+2.3,y+2.3),(x-2.3,y+2.3)]
        hi=[(x-1.05,y-1.05),(x+1.05,y-1.05),(x+1.05,y+1.05),(x-1.05,y+1.05)]
        for i in range(4):
            a,c=lo[i],lo[(i+1)%4]; a2,c2=hi[i],hi[(i+1)%4]
            b.quad("roof",[a[0],13.4,-a[1]],[c[0],13.4,-c[1]],[c2[0],16.7,-c2[1]],[a2[0],16.7,-a2[1]])
        b.box("roof", x, y, 16.7, 17.05, 2.5, 2.5)   # flat cap/cresting base
        b.box("accent", x, y, 17.05, 17.4, 0.35, 0.35)
        b.box("glass", x+dx*2.0, y, 14.2, 15.4, 0.14, 0.75)  # oeil-de-boeuf in mansard
# central salients + porches E/W, 1-3-1 second-story rhythm (text)
for sgn in (-1,1):
    x = CX+sgn*(SX/2+0.55)
    b.box("wall", x, CY, 0, 11.4, 1.1, 8.5)
    b.box("roof", x+sgn*1.35, CY, 4.15, 4.6, 2.9, 7.2)       # porch roof
    for dy in (-2.7,2.7): b.box("trim", x+sgn*2.1, CY+dy, 0, 4.15, 0.34, 0.34)
    b.box("door", x+sgn*0.62, CY, 0.15, 3.5, 0.16, 1.7)
    b.box("glass", x+sgn*0.62, CY, 6.2, 9.9, 0.16, 1.5)      # salient window
setpts(b, rect(CX,CY,SX,SY))
panels(b, 1, 7, 3.3, 5.6, w=1.15, arch=True)   # east arched first story
panels(b, 3, 7, 3.3, 5.6, w=1.15, arch=True)   # west
panels(b, 1, 7, 6.6, 9.9, w=1.05)              # east second story
panels(b, 3, 7, 6.6, 9.9, w=1.05)
panels(b, 0, 3, 3.3, 5.6, w=1.15, arch=True)   # south/north three
panels(b, 2, 3, 3.3, 5.6, w=1.15, arch=True)
panels(b, 0, 3, 6.6, 9.9, w=1.05); panels(b, 2, 3, 6.6, 9.9, w=1.05)
finish(b, 11.0, 17.4,
 ["Text: brick/concrete finish 115x69ft, two stories above basement, long faces E/W, corner towers w/ sharp mansard troncs, pseudo-rustication, arched 1st windows, 7 E/W 2nd windows 1-3-1 w/ central salient over door+porches, 3 N/S, modillion cornice; University Theatre joined to west face",
  "Photos viewed: east facade pale mansard corner towers, rusticated walls, arched/tall windows; Deady+Villard photos (72001082) show both halls as separate buildings",
  "Duplicate: 72001082 and 72001083 share GERS 9edd8339-ccb2-4241-a01b-77e80563aee3, same footprint geometry - modelled once, both refs in metadata"],
 ["HELD duplicate + merged footprint: 78.7x44.6m/2740m2 vs nomination 35x21m; theatre/additions merged, historic block placed at east envelope only",
  "Render1: mansard read as hip, tower caps squat - mansard steepened/inset, caps raised, porch enlarged"], az=AZ, held=True,
 held_reason="duplicate GERS packet with 72001082 (Deady and Villard Halls combined listing) and merged/oversize footprint (78.7x44.6m vs nomination 115x69ft; University Theatre joined west) - not publishable as sited, needs rematch/split",
 extra_refs=["72001082"],
 mismatch="Footprint merged/oversize + duplicate GERS; see heldReason",
 height_note="Overture heightM 8.93 below two-stories+basement+mansard text/photo form; eave 11, tower caps 16.6")

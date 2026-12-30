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
from footprint_builder import B, record
import footprints
FOOTPRINTS=[
 {'gersId':'33e00452-a0e2-4cb6-8a62-04bb8241d60f','version':4,
  'outline':[[-123.4017437,42.5846377],[-123.4017844,42.5847395],[-123.4019118,42.5847118],[-123.4019256,42.5847464],[-123.4020737,42.5847143],[-123.4020192,42.584578],[-123.4017437,42.5846377]]},
]
footprints.use(FOOTPRINTS, name='Hugo Community Baptist Church')
from _oregon_helpers import T
from _oregon_finish import finish
REF="90001587"; AZ=320  # render1 az200 hid S bays; az320 = photo W front+S side
# Evidence: Text S7 read - Craftsman frame church 1910-13, sanctuary 24x37ft
# steep gable, vestibule telescoped from W end w/ square louvered belfry
# straddling its ridge (wood-shingle roofs, verge boards, exposed rafters),
# 8ft E lean-to (1915), perpendicular fellowship ell centered on N side w/
# lavatory lean-to, shiplap siding, water table/corner boards/frieze, S side
# 3 elongated vertically-divided sash bays, 1 N window, fellowship 2+2 sash,
# overall 39x45ft, cross on belfry front, ramp/deck NW angle. Contributing
# parsonage/teacherage separate SE - NOT in this model.
# Photos viewed: W front close-up, W front corner/fellowship+ramp, E rear, parsonage.
# FOOTPRINT HELD: ML polygon 27.0x18.6m/328m2 vs documented overall 11.9x13.7m
# T-plan (~110m2); blob merges church+surroundings. Model at documented scale
# oriented to footprint long edge (~16deg), centered in polygon; rematch needed.
b=B(REF, wall=(0.93,0.91,0.86), roof=(0.28,0.26,0.24), trim=(0.97,0.95,0.90), accent=(0.45,0.38,0.30))
# local: +u east (sanctuary axis, front at -u), +v north; yaw from footprint e5
t=T(b,b.cx,b.cy,16)
# sanctuary 11.3 x 7.3, eave 3.4 ridge 6.3 steep
t.walls(0,0,11.3,7.3,3.4,mat="wall"); t.gable(0,0,11.3,7.3,3.4,6.3,axis="u",over=0.45)
# E lean-to 2.4 long, shed roof
t.walls(6.85,0,2.4,6.6,2.7,mat="wall"); t.slab(6.85,0,2.7,6.9,3.15,mat="roof",thick=0.5)
# vestibule telescoped W 2.3 x 3.7
t.walls(-6.8,0,2.3,3.7,3.0,mat="wall"); t.gable(-6.8,0,2.3,3.7,3.0,4.7,axis="u",over=0.35)
# fellowship ell N: 4.9 wide, extends 4.6 north of sanctuary wall, gable axis v
t.walls(0,5.9,4.9,4.6,2.9,mat="wall"); t.gable(0,5.9,4.9,4.6,2.9,4.7,axis="v",over=0.4)
t.walls(3.1,6.4,1.3,3.4,2.4,mat="wall"); t.slab(3.1,6.4,1.6,3.7,2.75,mat="roof",thick=0.45)  # lavatory lean-to E of ell
# belfry straddling vestibule ridge: square louvered, cap, cross
t.box(-6.8,0,4.2,6.45,1.7,1.7,"wall")  # render1 belfry read as dormer; taller/wider
for (nu,nv,cu,cv) in [(0,-1,-6.8,-0.78),(0,1,-6.8,0.78),(-1,0,-7.58,0),(1,0,-6.02,0)]:
    t.panel(cu,cv,nu,nv,5.05,5.95,w=0.95,mat="accent")
# INDEPENDENT REVIEW fix: belfry roof is a GABLE (front triangular gable, wood
# shingles, photo p.3), not a pyramid cap; cross is large/white on the VESTIBULE
# gable below the belfry (text: 'cross on lower front of belfry' / photo), not
# small brown on the belfry face.
t.gable(-6.8,0,1.7,1.7,6.45,7.45,axis="u",over=0.28)
t.box(-8.06,0,3.15,4.30,0.14,0.24,"trim"); t.box(-8.06,0,3.82,4.06,0.14,0.92,"trim")  # white cross, vestibule gable
t.panel(-6.8,-1.85,0,-1,1.15,2.55,w=0.65); t.panel(-6.8,1.85,0,1,1.15,2.55,w=0.65)  # vestibule side sash (photo)
# openings: front double door, S 3 tall sash, N 1, fellowship W2+N2, lean-to door E
t.panel(-7.95,0,-1,0,0.05,2.45,w=1.5,mat="door")
for cu in (-3.6,0,3.6): t.panel(cu,-3.65,0,-1,1.0,2.95,w=0.95)
t.panel(-3.6,3.65,0,1,1.0,2.95,w=0.95)
for cv in (5.0,7.0): t.panel(-2.45,cv,-1,0,1.0,2.5,w=0.9)
for cu in (-1.2,1.2): t.panel(cu,8.2,0,1,1.0,2.5,w=0.9)
t.panel(8.05,0,1,0,0.05,2.1,w=0.9,mat="door")
# entry steps + NW ramp/deck w/ lattice skirt (photo)
t.box(-8.55,0,0,0.55,1.1,2.4,"accent")
t.box(-7.6,3.1,0,0.75,3.6,1.5,"accent"); t.box(-7.6,3.1,0.75,1.45,3.6,0.09,"trim")
finish(b,3.4,7.45,
 ["Text: 24x37ft steep-gable sanctuary, W vestibule + square louvered belfry on ridge, 8ft E lean-to, N fellowship ell + lavatory lean-to, shiplap, S 3 elongated sash/1 N, fellowship 2+2 sash, overall 39x45ft, belfry cross, NW ramp",
  "Photos viewed: white shiplap, dark shingle roofs, belfry+cross, front steps/ramp lattice, fellowship ell; parsonage separate (contributing, not modeled)"],
 ["HELD: ML footprint 328m2/27.0x18.6m vs documented 39x45ft T-plan ~110m2; model at documented scale inside polygon, rematch required",
  "Parsonage/teacherage (2nd contributing building) outside matched footprint, omitted and labelled; rafter tails/verge boards simplified"],
 held=True, held_reason="Footprint oversize/merged ML blob: 328m2 vs documented 39x45ft (~110m2) T-plan church; model at documented scale, needs rematch",
 mismatch="area 328m2 vs ~110m2 documented; dims 27.0x18.6m vs 13.7x11.9m overall",
 az=AZ, height_note="Steep gable+belfry from text/photos; Overture heightM 4.84 below belfry cap, rejected as main-roof estimate")

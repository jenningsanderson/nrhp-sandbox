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
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'63c93b01-b722-4e89-95d7-3f58f3127e94','version':2,
  'outline':[[-123.7825661,46.1967922],[-123.7822382,46.1968052],[-123.7822522,46.1969749],[-123.7826647,46.1969585],[-123.7827056,46.1969569],[-123.7826916,46.196788],[-123.7826636,46.1967891],[-123.782649,46.196612],[-123.7824566,46.1966197],[-123.7824667,46.1967412],[-123.7825615,46.1967375],[-123.7825661,46.1967922]]},
]
footprints.use(FOOTPRINTS, name="Union Fishermen's Cooperative Packing Company Alderbrook Station")
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="91000053"; AZ=35
# INDEPENDENT REVIEW: nomination Text read + Photos pp.1-20 viewed (cache
# now present). Netshed 100x60ft, 3 floors on piling grid, board-and-batten,
# 3x4.5ft windows one per bay, SHALLOW gable roof (not gambrel; photos
# 1/2/6), NE rebuilt section corrugated metal; machine shop 36x36ft gable;
# cabin 12x26ft+additions, shiplap, SE of shop; boat lift 20x33ft NW.
# Footprint L merges netshed with south shop/cabin leg -> HELD merged.
b=B(REF, wall=(0.48,0.30,0.22), roof=(0.42,0.38,0.34), trim=(0.88,0.84,0.76), accent=(0.36,0.24,0.18))
def win(x,y,yaw,h0,h1,w=0.92):
    b.box("trim",x,y,h0-0.08,h1+0.08,w+0.2,0.14,yaw=yaw)
    b.box("glass",x,y,h0,h1,w,0.18,yaw=yaw)
# netshed mass rooted in north footprint block
b.walls(9.5,0,"wall",rect(5.25,8.9,33.9,19.8))
# shallow gable roof, ridge E-W (photos 1/2/6); NE rebuilt third lighter metal
b.colors["metal"]=(0.62,0.62,0.60)
for sgn in (-1,1):
    ye=8.9+sgn*10.4
    b.quad("roof",[-12.1,9.7,-ye],[10.0,9.7,-ye],[10.0,11.7,-8.9],[-12.1,11.7,-8.9])
    b.quad("metal" if sgn>0 else "roof",[10.0,9.7,-ye],[22.6,9.7,-ye],[22.6,11.7,-8.9],[10.0,11.7,-8.9])
for x in (-11.7,22.2):
    b.tri("wall",[x,9.5,1.3],[x,9.5,-19.1],[x,11.7,-8.9])
# pilings under river (north/east) edges, visible in photos 1/2
for x in range(-10,22,4): b.box("accent",x,19.3,-0.0,1.1,0.35,0.35)
for y in range(0,19,4): b.box("accent",22.5,y,-0.0,0.35,0.35,0.35)
# south leg: machine shop (W, gable end S as photo 4) + light shiplap cabin
# (E/SE of shop, photo 2) as distinct masses inside merged footprint
b.colors["cabin"]=(0.82,0.78,0.70)
b.walls(5.2,0,"accent",rect(-3.2,-13.35,10.6,14.0))
gable_prism(b,-3.2,-13.35,10.6,14.0,5.2,8.6,axis="y",gable_mat="accent")
b.walls(3.1,0,"cabin",rect(4.0,-15.6,4.6,8.6))
gable_prism(b,4.0,-15.6,4.6,8.6,3.1,5.0,axis="y",gable_mat="cabin")
prism(b,3.2,-13.5,0.14,4.6,6.4,mat="roof",n=8)  # cabin stove pipe
b.box("door",4.0,-20.05,0,2.4,1.0,0.18)        # cabin south door
b.box("door",-3.2,-20.45,0,3.6,3.2,0.18)       # shop big south door
# pier deck south of netshed (photo boardwalk on pilings)
b.box("accent",5.0,-3.2,0.25,0.55,30,3.4)
for x in range(-9,21,4): b.box("accent",x,-4.7,-0.0,0.3,0.35,0.35)
# window rows: 3 floors long faces, ends, boathouse
for h0 in (1.2,4.3,7.3):
    for x in range(-9,21,3):
        win(x,-1.08,0,h0,h0+1.37); win(x,18.88,0,h0,h0+1.37)
    for y in (3,8.9,14.5):
        win(-11.78,y,math.pi/2,h0,h0+1.37); win(22.28,y,math.pi/2,h0,h0+1.37)
for x in (-6.5,0.0): win(x,-20.45,0,1.4,3.0,0.95)
for y in (-17,-10): win(-8.6,y,math.pi/2,1.4,3.0,0.95)
b.box("door",12,-1.1,0,3.0,1.6,0.2)  # ground door, photo pale entry bay
b.box("trim",12,-1.05,3.0,3.35,2.2,0.25)
MATS=[{"kind":"nominationText","cache":f"conflation/oregon/cache/{REF}-Text.pdf","note":"independent review: read Sec.7-8"},
 {"kind":"nominationPhotos","cache":f"conflation/oregon/cache/{REF}-Photos.pdf","note":"independent review: viewed pp.1-20 (photos 1-10 + captions)"},
 {"kind":"substituteText","url":"https://en.wikipedia.org/wiki/Union_Fishermen%27s_Cooperative_Packing_Company_Alderbrook_Station","note":"sculptor substitute, superseded by nomination"}]
finish(b,9.7,11.7,
 ["Nomination Sec.7: 100x60ft 3-floor boat/net shed on 10x20ft piling grid, board-and-batten, 3x4.5ft windows one per bay, roll roofing + corrugated metal NE rebuild; 36x36ft machine shop; 12x26ft cabin SE of shop",
  "Nomination photos 1/2/4/6 viewed: shallow gable netshed roof, 3 window rows, pilings at river edge, steep gable-end machine shop, light shiplap cabin with stove pipe"],
 ["HELD: Overture footprint L merges netshed + machine shop + cabin/pier (3 contributing buildings in one polygon); modelled as distinct masses but not publishable as single building",
  "Boat-lift (20x33ft, NW corner) and pier/net-rack extent not separately massed; cabin additions simplified"],
 materials=MATS,held=True,held_reason="merged footprint: 3 contributing buildings (netshed+boathouse/shop+cabin/pier) in one Overture polygon",
 mismatch="footprint 909m2 L-shape vs netshed documented 18x30m; south leg is separate contributing mass",az=AZ,
 height_note="Overture heightM 5.23 contradicts 3-story netshed; eave 9.7/ridge 11.7 from nomination-photo proportions (shallow gable)")

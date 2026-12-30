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
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'08829649-6a5c-466f-b91f-70ec54c0ae7b','version':3,
  'outline':[[-122.7128877,42.198686],[-122.7133663,42.1988433],[-122.7134065,42.1987737],[-122.7134333,42.1987678],[-122.7134682,42.1987081],[-122.7134601,42.1986903],[-122.7135135,42.1985974],[-122.7130349,42.1984401],[-122.7128877,42.198686]]},
]
footprints.use(FOOTPRINTS, name='Ashland Oregon National Guard Armory')
from _oregon_helpers import T, panels, band
import _oregon_tranche1_helpers as H
from _oregon_finish import finish
REF="87001564"; AZ=220
# Evidence: 1912-13 Castellated stucco reinforced-concrete armory, 150x88.5ft,
# 2 stories+daylight basement; west admin volume flat roof, battlemented central
# entrance pavilion + corner bays/towers, 4 bays flank entrance; east drill-hall
# volume buttressed, vaulted (bowstring) roof, 2 louvred ventilators, clerestory
# tripartite banks (4 south/5 north), large segmental-arched tripartite windows
# centred 2nd story each elevation. Photos: pale stucco, dark base, arched
# central pavilion w/ tripartite window over entry, stepped battlements, viga
# blocks, south drill-hall vault + arched entry bay, exterior stair (modern).
b=B(REF, wall=(0.82,0.79,0.72), roof=(0.45,0.43,0.40), trim=(0.90,0.87,0.80), accent=(0.55,0.50,0.42))
b.colors["stone"]=(0.48,0.46,0.43); b.colors["tile"]=(0.35,0.45,0.48)
t=T(b,b.cx,b.cy,-24)  # u: west(-12)->east(32.8) long axis; v: south(-15.6)->north(14.3)
b.walls(1.0,mat="stone")            # daylight basement / dark base (photo)
b.walls(7.6,0.95)                   # footprint-rooted stucco walls
band(b,7.35,7.85,"trim",0.16)       # cornice/parapet cap
# admin flat roof (west third) + drill-hall vault (east two-thirds)
t.slab(-5,-0.5,14.5,28.0,7.75,"roof")
# vault: segmented barrel across v, along u=2..32.6
for i in range(9):
    v0=-15.2+i*3.8; v1=v0+3.8
    h=lambda v: 7.55+1.35*max(0,math.cos(v/15.2*math.pi/2))**0.8  # independent review: photo vault ridge barely above admin parapet
    for uu in (2.5,10,17.5,25):
        b.quad("roof",t.P(uu,v0,h(v0)),t.P(uu+7.6,v0,h(v0)),t.P(uu+7.6,v1,h(v1)),t.P(uu,v1,h(v1)))
for v in (-15.2,15.2): pass
# east gable/vault end wall + battlemented central section (text east elevation)
for i in range(8):
    v0=-14+i*3.5; v1=v0+3.5
    h=lambda v: 7.55+1.35*max(0,math.cos(v/15.2*math.pi/2))**0.8
    b.quad("wall",t.P(32.55,v0,7.4),t.P(32.55,v1,7.4),t.P(32.55,v1,h(v1)),t.P(32.55,v0,h(v0)))
# two louvred ventilators on vault ridge
for u in (11,24):
    t.box(u,0,8.55,9.35,3.2,1.7,"trim"); H.gable_prism(b,*t.pt(u,0),3.7,2.1,9.35,9.8,axis="x",yaw=t.yaw)
# battlements: corner towers + parapet merlons on admin volume
for u,v in [(-11,13.2),(-11,-14.4),(1.2,13.4),(1.2,-14.6)]:
    t.box(u,v,0,8.75,2.6,2.6,"wall")
    for du in (-0.85,0,0.85): t.box(u+du,v,8.75,9.25,0.55,2.7,"trim")
# central entrance pavilion (west, u=-12): projecting, arched top, tripartite window
t.box(-12.3,-0.5,0,8.9,1.6,7.5,"wall")
# stepped/arched pavilion cap (photo), not a pediment
t.box(-12.3,-0.5,8.9,9.45,1.6,5.6,"wall"); t.box(-12.3,-0.5,9.45,9.85,1.6,3.4,"wall")
for dv in (-3.3,3.3): t.box(-12.3,-0.5+dv,8.9,9.6,1.6,0.7,"trim")
for dv,w in [(-1.7,0.95),(0,1.25),(1.7,0.95)]:
    t.panel(-13.15,-0.5+dv,-1,0,5.1,7.7,w,"glass",arch=True)
t.panel(-13.15,-0.5,-1,0,0.05,3.3,1.9,"door")          # double entry
t.box(-13.2,-0.5,3.45,3.95,0.25,2.6,"tile")            # tile pendant motif band
t.box(-14.1,-0.5,0,0.55,1.6,4.6,"stone")               # entry steps/plinth
for dv in (-2.6,2.6): t.box(-13.9,-0.5+dv,0.5,1.35,0.9,0.9,"trim")  # planter/shell plinths
# west facade bays: 4 flank entrance each side (edges 1..5 composite) - panels on long sides instead below
# north (edge0) & south (edge6) elevations: admin windows + drill-hall clerestory banks + buttresses
for edge,sgn in [(0,1),(6,-1)]:
    panels(b,edge,9,1.5,3.9,w=1.35)                    # ground casements w/ transoms
    panels(b,edge,9,4.9,6.9,w=1.15)                    # upper 1/1 sash / clerestory rhythm
    panels(b,edge,12,0.18,0.85,w=0.8)                  # basement windows
# buttresses along drill hall (south/north), shallow piers
for u in (5,11,17,23,29):
    for v in (-15.55,15.0): t.box(u,v,0,7.5,0.85,0.75,"accent")
# large arched tripartite windows centred on south/north drill hall + south entry bay
for v,sgn in [(-15.75,-1),(15.2,1)]:
    for du in (-1.55,0,1.55): t.panel(17+du,v,0,sgn,4.7,6.9,1.15,"glass",arch=True)
t.panel(17,-15.8,0,-1,0.05,3.6,2.0,"door",arch=True)  # south primary entrance echoing facade
# east elevation: central loading door + windows
t.panel(32.75,-0.5,1,0,0.05,3.8,2.6,"accent")
for v in (-9,-5,5,9): t.panel(32.75,v,1,0,2.2,4.2,1.1,"glass")
for v in (-3.2,2.2): t.panel(32.75,v,1,0,5.0,6.8,1.0,"glass",arch=True)
# west facade windows flanking pavilion (4 bays/side, text)
for v in (-12.5,-9.5,-6.5,4.5,7.5,10.5):
    t.panel(-10.65,v,-1,0,1.5,3.9,1.25,"glass"); t.panel(-10.65,v,-1,0,4.9,6.9,1.05,"glass")
# viga blocks under parapet on admin corners
for u in (-11,-7,-3,1):
    for v in (-15.75,15.2): t.box(u,v,6.95,7.35,0.5,0.35,"accent")
finish(b,7.6,9.85,
 ["Text: 1912-13 Castellated stucco reinforced concrete, 150x88.5ft, 2 stories+daylight basement; west admin flat roof w/ battlemented central entrance pavilion+corner bays, 4 bays flank entrance; east buttressed drill hall vaulted roof, 2 louvred ventilators, clerestory tripartite banks 4S/5N, segmental-arched tripartite windows centred each elevation; viga blocks, tile pendant motif",
  "Photos viewed (historic+1980s): pale stucco, dark base, arched central pavilion tripartite window over entry, stepped battlements, corner towers, south vaulted drill hall w/ arched entry, tall ground casements, smaller upper sash"],
 ["Admin/drill-hall split placed at ~1/3 length from photos (text gives no dimension); vault rise estimated from photo vs 27m width; modern exterior stair omitted as non-historic; stucco colour inferred (B&W photos)"],
 az=AZ,height_note="Overture heightM 8.04 ~ parapet; independent review lowered vault ridge to 8.9 (photo: barely above parapet), ventilator cap 9.85")

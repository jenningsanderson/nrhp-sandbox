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
 {'gersId':'e0a8891a-5382-43ca-a207-8c28b15d7396','version':3,
  'outline':[[-122.9131966,42.3721267],[-122.913207,42.3721375],[-122.9134639,42.3720041],[-122.9133085,42.3718409],[-122.9132873,42.3718519],[-122.9132387,42.3718007],[-122.9132609,42.3717891],[-122.9129516,42.3714631],[-122.9128828,42.3714988],[-122.9128347,42.371448],[-122.9128981,42.3714152],[-122.9126763,42.3711814],[-122.9125787,42.371232],[-122.9125211,42.3711712],[-122.9124652,42.3712002],[-122.9121491,42.3713638],[-122.9122792,42.3715009],[-122.9122542,42.3715139],[-122.9120987,42.3715943],[-122.9122555,42.3717596],[-122.9122089,42.3717838],[-122.9122488,42.3718258],[-122.9122894,42.3718047],[-122.9125998,42.3721318],[-122.9126163,42.3721233],[-122.912667,42.3721767],[-122.9126543,42.3721833],[-122.9128061,42.3723428],[-122.9130534,42.3722144],[-122.9130454,42.372206],[-122.9126185,42.3717574],[-122.9127703,42.3716786],[-122.9131966,42.3721267]]},
]
footprints.use(FOOTPRINTS, name='Central Point Public School')
from _oregon_helpers import T
from _oregon_tranche1_helpers import cone
from _oregon_finish import finish
REF="80003321"; AZ=150
# Evidence: Text Item 7 read + Photos viewed (north/front, south, east, west,
# bell-tower detail). Central Point Public School, simplified American
# Renaissance, 3-story brick masonry on high concrete basement, rectangular
# 90x66ft, hip-roofed main block with slate diaper-pattern roof, wide eave
# overhang + plain frieze, pyramidal-roofed wooden bell tower above eaves at
# principal (north) facade with metal/wood siding, louvered openings, lattice
# railings, wide tower eaves, 4 corner turret finials + roof finial, 2 brick
# chimneys, tall windows in contiguous banks of five, segmental-arched
# individual windows, small basement windows, semicircular-arched recessed
# central portal with concrete name/date panel; east concrete storage unit.
# FOOTPRINT WRONG: queue polygon is 6506m2 / 112x130m - the whole merged
# school campus (1925 high school, Camp White cottages, later buildings in
# text), not the 551m2 historic block. Historic block modelled at text dims,
# oriented to the campus/street grid (35deg), placed in the northern part of
# the complex; HELD for rematch to a historic-block footprint.
b=B(REF, wall=(0.58,0.36,0.28), roof=(0.34,0.34,0.38), trim=(0.82,0.79,0.72),
    accent=(0.45,0.40,0.34))
b.colors.update({"brick":(0.58,0.36,0.28),"conc":(0.84,0.82,0.76),
                 "wood":(0.62,0.54,0.44),"slate":(0.36,0.38,0.42)})
# u=NE along principal facade (street grid), v=NW (front); northern complex
t=T(b,-2.0,48.0,35)
SU,SV=27.4,20.1; EAVE,RIDGE=10.6,14.2
t.walls(0,0,SU,SV,2.7,mat="conc")               # high concrete basement
t.walls(0,0,SU,SV,EAVE,2.65,mat="brick")
for k in range(8):  # open segmented eave/frieze band, no box top cap
    u0,u1=-(SU+0.9)/2+k*(SU+0.9)/8,-(SU+0.9)/2+(k+1)*(SU+0.9)/8
    for sgn in (1,-1):
        b.quad("trim",t.P(u0,sgn*(SV+0.9)/2,EAVE-0.75),t.P(u1,sgn*(SV+0.9)/2,EAVE-0.75),
               t.P(u1,sgn*(SV+0.9)/2,EAVE),t.P(u0,sgn*(SV+0.9)/2,EAVE))
for sgn in (1,-1):
    b.quad("trim",t.P(sgn*(SU+0.9)/2,-(SV+0.9)/2,EAVE-0.75),t.P(sgn*(SU+0.9)/2,(SV+0.9)/2,EAVE-0.75),
           t.P(sgn*(SU+0.9)/2,(SV+0.9)/2,EAVE),t.P(sgn*(SU+0.9)/2,-(SV+0.9)/2,EAVE))
t.hip(0,0,SU,SV,EAVE,RIDGE,over=0.55,mat="slate")
# central front projection + arched portal + name panel
t.box(0,SV/2+0.35,0,EAVE,5.6,1.1,"brick")
t.panel(0,SV/2+0.92,0,1,0.05,3.6,w=3.0,arch=True,mat="trim")
t.panel(0,SV/2+0.98,0,1,0.05,3.35,w=2.45,arch=True,mat="door")
t.box(0,SV/2+0.95,3.85,4.55,3.6,0.18,"conc")   # PUBLIC SCHOOL name panel
for h0,h1 in [(5.0,7.6),(8.0,10.1)]:           # 3 windows above portal
    for u in (-1.7,0,1.7):
        t.panel(u,SV/2+0.92,0,1,h0,h1,w=1.0)
# Independent review render3: front is ASYMMETRIC (Text+photos #1/#8): bank of
# five at right/east (+u), only two segmental windows at left/west per level.
# Render2 wrongly mirrored banks both sides. Rear same physical sides.
for k in range(5):
    for h0,h1 in [(3.6,6.6),(7.3,10.0)]:
        t.panel(5.2+k*1.75,SV/2,0,1,h0,h1,w=1.25)
for u in (-6.8,-10.2):
    for h0,h1 in [(3.6,6.6),(7.3,10.0)]:
        t.panel(u,SV/2,0,1,h0,h1,w=1.1,arch=True)
for sgn in (1,-1):
    for k in range(3):
        t.panel(sgn*(5.5+k*3.4),SV/2,0,1,0.9,2.1,w=0.95,arch=True)
# sides: bank of five + individual segmental windows; basement small
for sgn in (1,-1):
    for k in range(5):
        v=-6.5+k*1.75
        for h0,h1 in [(3.6,6.6),(7.3,10.0)]:
            t.panel(sgn*SU/2,v,sgn,0,h0,h1,w=1.25)
    for v in (3.8,6.8):
        for h0,h1 in [(3.6,6.6),(7.3,10.0)]:
            t.panel(sgn*SU/2,v,sgn,0,h0,h1,w=1.1,arch=True)
    for v in (-6,-2,2,6):
        t.panel(sgn*SU/2,v,sgn,0,0.9,2.1,w=0.95,arch=True)
# rear: central arched door + banks (text/photo south elevation)
t.panel(0,-SV/2,0,-1,0.05,3.3,w=2.3,arch=True,mat="door")
for k in range(5):  # rear east bank (photo #2 left side)
    for h0,h1 in [(3.6,6.6),(7.3,10.0)]:
        t.panel(5.2+k*1.75,-SV/2,0,-1,h0,h1,w=1.25)
for u in (-6.8,-10.2):
    for h0,h1 in [(3.6,6.6),(7.3,10.0)]:
        t.panel(u,-SV/2,0,-1,h0,h1,w=1.1,arch=True)
for sgn in (1,-1):
    for k in range(3):
        t.panel(sgn*(5.5+k*3.4),-SV/2,0,-1,0.9,2.1,w=0.95,arch=True)
# east concrete storage unit 30x30ft (text) - low block on +u side
t.walls(SU/2+1.6,-3.0,3.2,9.1,2.55,mat="conc")  # protrudes ~3.2m (photo #3), not 6.4
for dv in (-3.0,0,3.0): t.slab(SU/2+1.6,-3.0+dv,3.2,3.05,2.7,mat="conc")
# 2 brick chimneys above eaves (text/photos)
for u,v in [(-8.5,3.5),(8.5,-3.5)]:
    p=t.pt(u,v); b.box("brick",p[0],p[1],RIDGE-2.2,RIDGE+1.1,1.0,1.0)
# bell tower above front eave: wood stages, louvered openings, wide eaves,
# pyramidal slate roof, corner turrets, finial (text + detail photo)
tv=SV/2-0.6
t.box(0,tv,EAVE-0.4,13.2,4.4,3.8,"wood")
t.box(0,tv,13.2,13.55,5.1,4.5,"trim")          # dentil cornice band
t.box(0,tv,13.55,16.2,4.2,3.6,"wood")
for nu,nv,cu,cv in [(0,1,0,tv+1.82),(0,-1,0,tv-1.82),(1,0,2.12,tv),(-1,0,-2.12,tv)]:
    t.panel(cu,cv,nu,nv,13.95,15.9,w=1.7,arch=True,mat="door")
t.box(0,tv,16.2,16.55,5.6,5.0,"trim")          # wide tower eaves
t.pyramid(0,tv,5.2,4.6,16.55,19.6,mat="slate")
for du in (-2.35,2.35):
    for dv in (-2.05,2.05):                    # corner turret finials
        t.box(du,tv+dv,16.2,17.25,0.55,0.55,"wood")
        p=t.pt(du,tv+dv); cone(b,p[0],p[1],0.48,17.25,18.05,mat="slate",n=4,phase=math.pi/4)
t.box(0,tv,19.55,20.45,0.16,0.16,"trim")       # roof finial
finish(b,EAVE,20.45,
 ["Text Item 7: simplified American Renaissance 3-story brick school 90x66ft on high concrete basement, hip slate roof, wide eave/frieze, wooden pyramidal-roofed bell tower above north eaves with louvered openings/corner turrets/finial, 2 brick chimneys, banks of five tall windows, segmental individual windows, small basement windows, semicircular-arched central portal with concrete name panel, east concrete storage unit",
  "Photos viewed: white basement, brick upper floors, banked windows, hip roof, prominent front bell tower with pyramid roof"],
 ["HELD: queue footprint 6506m2/112x130m is the whole merged campus (1925 high school + cottages + later buildings), not the 551m2 historic block; block modelled at text dims on street-grid orientation in northern complex, placement inferred - needs rematch",
  "Tower/chimney heights from photo proportions; fire escapes in photos omitted",
  "Render1->2 iteration recorded in README.md"],
 held=True,
 held_reason="Footprint is whole merged school campus (6506m2) vs historic block 551m2; modelled historic block only, placement inferred, needs rematch",
 mismatch={"footprintAreaM2":6506,"textBlockAreaM2":551,
           "note":"campus polygon includes 1925 high school, Camp White cottages and later buildings per nomination text"},
 az=AZ,height_note="Eave 10.6m/hip ridge 14.2m from 3-story text + photo proportions (Overture heightM 5.92 is campus average); tower finial 20.45m")

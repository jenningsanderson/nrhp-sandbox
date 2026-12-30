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
 {'gersId':'19563f84-eb7f-4e60-905d-a3a9a985b086','version':1,
  'outline':[[-122.700191,45.5287531],[-122.7001933,45.5288183],[-122.7004552,45.5288138],[-122.7004516,45.5287101],[-122.7001895,45.5287146],[-122.7001902,45.5287343],[-122.7001709,45.5287346],[-122.7001716,45.5287534],[-122.700191,45.5287531]]},
]
footprints.use(FOOTPRINTS, name='Portland Fire Station No. 17')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="87000311"; AZ=305
# Evidence: 1912 Fire Station 17, 38x68ft plan (footprint 11.5x20.4m matches),
# 2 stories, 34ft to peak, faces west; red clinker brick facade, cement
# plaster sides/back, peaked roof step-gabled parapet diamond cream brick +
# PFD initials, wide sheet-metal cornice on consoles, diamond-in-rectangle
# cream frieze panels, cream pilasters/lintels/sills, central recessed
# semicircular Palladian pair Ionic columns, dual engine bays cream lintels,
# pedimented portico Ionic columns tile roof, cream base courses; two-story
# hose drier rear (east protrusion in footprint).
b=B(REF, wall=(0.78,0.72,0.62), roof=(0.38,0.35,0.32), trim=(0.88,0.82,0.68), accent=(0.30,0.26,0.22))
b.colors["brick"]=(0.55,0.30,0.22); b.colors["glass"]=(0.22,0.28,0.32); b.colors["door"]=(0.42,0.34,0.26)
EAVE=8.35; CY=1.15
b.walls(EAVE)  # cement plaster sides/back
b.box("brick",-16.58,CY,0,EAVE,0.30,11.6)  # proud of slanted west edge       # clinker brick west facade
b.box("trim",-16.78,CY,0,0.85,0.18,11.6)        # cream base courses
# low-pitched roof behind parapets + side parapet bands
gable_prism(b,-6.05,CY,20.7,11.9,8.15,9.55,axis="x",over=0.15,gable_mat="wall")
band(b,EAVE,8.75,"wall",0.08)
# stepped parapet gable on west front to 34ft/10.36m peak
for (w,h) in ((11.6,8.95),(8.6,9.55),(5.4,10.05),(2.6,10.36)):
    b.box("brick",-16.58,CY,8.35,h,0.42,w)
b.box("trim",-16.86,CY,8.95,9.45,0.16,1.7)      # PFD plaque (indep: below diamond, was overlapping)
# cream diamond in stepped gable (quad in YZ plane)
b.quad("trim",[-16.90,10.30,-CY],[-16.90,10.02,-(CY+0.34)],[-16.90,9.74,-CY],[-16.90,10.02,-(CY-0.34)])
# cornice + consoles + diamond frieze panels west
b.box("trim",-16.88,CY,8.02,8.38,0.75,12.1)
for k in range(9):
    y=CY-5.2+k*1.3
    b.box("trim",-16.82,y,7.62,8.05,0.5,0.28)
    if k<8:
        yy=y+0.65
        b.quad("trim",[-16.80,7.98,-yy],[-16.80,7.80,-(yy+0.42)],[-16.80,7.62,-yy],[-16.80,7.80,-(yy-0.42)])
def west(y,h0,h1,w,mat="glass",arch=False):
    b.box("trim",-16.80,y,h0-0.12,h1+0.12,0.20,w+0.26)
    b.box(mat,-16.88,y,h0,h1,0.20,w)
    if arch:
        b.box("trim",-16.84,y,h1,h1+0.42,0.22,w*0.85)
        b.box(mat,-16.92,y,h1,h1+0.30,0.22,w*0.62)
# dual engine bays + central door
for y in (CY-3.35,CY+3.35):
    west(y,0.05,3.85,3.55,"glass")  # indep: historic glazed-panel doors (photos), was solid brown slab
    for k in range(5): b.box("trim",-17.02,y-1.6+k*0.8,0.15,3.75,0.08,0.13)
    for hh in (0.95,1.9,2.85): b.box("trim",-17.02,y,hh,hh+0.13,0.08,3.5)
    b.box("door",-17.0,y,0.05,0.85,0.07,3.5)  # solid lower panel
west(CY,0.05,3.45,1.45,"door")
# pedimented portico, Ionic columns, tile roof
for dy in (-1.05,1.05):
    prism(b,-17.65,CY+dy,0.27,0,3.55,mat="trim",n=10)
    b.box("trim",-17.65,CY+dy,3.55,3.82,0.66,0.66)
b.box("roof",-17.15,CY,3.82,4.05,1.95,3.35)
b.tri("trim",[-18.05,4.05,-(CY-1.68)],[-18.05,4.05,-(CY+1.68)],[-18.05,4.78,-CY])
# second story: large side windows, small windows, central Palladian pair
west(CY-4.55,4.95,7.35,1.85); west(CY+4.55,4.95,7.35,1.85)
west(CY-2.25,5.35,7.05,0.92); west(CY+2.25,5.35,7.05,0.92)
west(CY-0.58,4.9,7.3,0.95,arch=True); west(CY+0.58,4.9,7.3,0.95,arch=True)
b.box("trim",-16.84,CY,4.75,7.75,0.14,0.34)  # Palladian centre mullion/column
for dy in (-5.65,-3.45,3.45,5.65):  # cream pilasters
    b.box("trim",-16.80,CY+dy,4.55,7.62,0.22,0.5)
# plaster sides sparse windows; rear + hose drier
panels(b,1,4,5.1,7.1,w=1.0); panels(b,1,3,1.5,3.3,w=0.95)
panels(b,3,4,5.1,7.1,w=1.0); panels(b,3,3,1.5,3.3,w=0.95)
panels(b,0,2,5.1,7.1,w=1.0)
b.walls(8.85,mat="wall",pts=[[4.3,-2.2],[5.8,-2.1],[5.7,-0.1],[4.3,-0.1]])  # hose drier tower
b.box("roof",5.05,-1.15,8.85,9.1,1.8,2.5)
b.box("glass",5.86,-1.15,2.2,7.6,0.16,0.5)  # narrow drier slit
finish(b,EAVE,10.36,
 ["Text Sec7: 38x68ft 2-story, 34ft to peak, faces west; red clinker facade/cement plaster sides-back; step-gabled parapet diamond cream brick+PFD; sheet-metal cornice on consoles; diamond frieze panels; cream pilasters/lintels/sills; central semicircular Palladian pair; dual engine bays; pedimented Ionic portico tile roof; cream base; two-story hose drier rear",
  "Photos viewed (12): historic west facade c1916, bay doors/portico detail, 1986 west/south/north/rear hose tower, interiors"],
 ["Engine doors modelled glazed-panel historic form (photos) though roll-up replacements existed at nomination; text says owner intended restoring swing doors",
  "Overture heightM 9.0 vs text 34ft/10.36m peak - text adopted for stepped parapet peak"],
 az=AZ,height_note="Peak 10.36m = text 34ft; eave 8.35; Overture heightM 9.0 is roof/parapet intermediate")

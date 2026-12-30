# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'ec7161ca-bb5e-4ea2-9deb-b9d851623bc0','version':2,
  'outline':[[-122.6921538,45.519811],[-122.6921084,45.5197981],[-122.692196,45.5196399],[-122.6922196,45.5196463],[-122.6922506,45.5195879],[-122.692223,45.5195816],[-122.692245,45.519546],[-122.6920734,45.5194983],[-122.6918543,45.5198882],[-122.6920239,45.5199348],[-122.6920367,45.5199111],[-122.6920643,45.5199185],[-122.6919968,45.5200412],[-122.6921388,45.5200805],[-122.6922885,45.5198115],[-122.6921721,45.5197794],[-122.6921538,45.519811]]},
]
footprints.use(FOOTPRINTS, name='Zion Lutheran Church')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="96000169"; AZ=35
# INDEPENDENT REVIEW: nomination Text+Photos cache read/viewed. Was substitute:
# Belluschi 1950 Northwest Regional, Willamina rose brick, 38ft high >150ft
# long, nave windowless w/ square glass blocks in brick, chancel full-height
# multicolour glass east, wide-hipped redwood-shingle roof over narthex on thin
# wood columns, copper angel doors (Littman), spire 58ft at narthex/nave
# juncture hiding roof break, linked 2-story hall/education wing ~100ft north.
# NOT photo-reviewed.
b=B(REF,wall=(0.62,0.36,0.28),roof=(0.40,0.27,0.19),trim=(0.55,0.38,0.24),accent=(0.55,0.32,0.18))
b.colors["glassblock"]=(0.75,0.82,0.80); b.colors["copper"]=(0.45,0.55,0.45)
b.walls(6.6)                                  # brick nave+hall merged footprint
# INDEPENDENT REVIEW (nomination Text+Photos): distinct roofs, was one hip
# over merged L with chancel N / doors S (reversed). Nave pitched roof S,
# wide-hipped narthex roof N on colonnade, hall roof NE arm, spire at break.
a,c=b.edges()[7]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
def centre(t,inset=6.0):
    return (a[0]+(c[0]-a[0])*t-n[0]*inset, a[1]+(c[1]-a[1])*t-n[1]*inset)
nx,ny=centre(0.40); gable_prism(b,nx,ny,38,12.4,6.6,11.6,axis="x",over=0.45,yaw=yaw)
tx,ty=centre(0.87); hip_prism(b,tx,ty,15.5,14.6,4.6,9.1,over=0.7,yaw=yaw,ridge_frac=0.32)
gable_prism(b,0.5,22.5,16,11.2,6.4,8.9,axis="x",over=0.5,yaw=yaw)  # parish hall NE arm
# 10in glass blocks, EAST nave wall only, between chancel (S) and narthex (N)
for k in range(44):
    t=0.24+0.54*((k*0.618)%1); h=1.2+4.8*((k*0.754877666)%1)
    x,y=a[0]+(c[0]-a[0])*t+n[0]*0.10,a[1]+(c[1]-a[1])*t+n[1]*0.10
    b.box("glassblock",x,y,h,h+0.36,0.36,0.16,yaw=yaw)
# chancel glass 28x22ft at SOUTH end of east wall (was wrongly at north edge8)
for t in (0.045,0.105,0.165):
    x,y=a[0]+(c[0]-a[0])*t+n[0]*0.12,a[1]+(c[1]-a[1])*t+n[1]*0.12
    b.box("glass",x,y,0.5,6.55,2.45,0.18,yaw=yaw)
    b.box("trim",x,y,3.4,3.58,2.45,0.22,yaw=yaw)
# copper angel doors under narthex porch at NORTH end + slender colonnade E
mx,my=a[0]+(c[0]-a[0])*0.90,a[1]+(c[1]-a[1])*0.90
b.box("copper",mx+n[0]*0.14,my+n[1]*0.14,0,3.3,3.4,0.18,yaw=yaw)
for t in (0.80,0.87,0.94,0.99):
    x,y=a[0]+(c[0]-a[0])*t+n[0]*2.9,a[1]+(c[1]-a[1])*t+n[1]*2.9
    b.box("trim",x,y,0,4.45,0.20,0.20)
# hall ribbon windows E (edge11) + N (edge12); nave W/S windowless (no panels)
panels(b,11,7,4.4,5.9,w=0.9); panels(b,11,4,1.0,2.8,w=1.1)
panels(b,12,4,4.4,5.9,w=0.9); panels(b,12,4,1.0,2.8,w=1.1)
# slender copper spire on square two-tier cupola + cross, at roof break t~0.79
sx,sy=centre(0.79)
prism(b,sx,sy,1.30,8.4,10.7,mat="trim",n=4,phase=yaw)
cone(b,sx,sy,1.08,10.7,17.7,mat="copper",n=4,phase=yaw)  # 58ft, needle not fat cone
b.box("copper",sx,sy,17.7,18.85,0.09,0.09); b.box("copper",sx,sy,18.25,18.34,0.75,0.09,yaw=yaw)
finish(b,6.6,18.85,
 ["Nomination Text+Photos read/viewed in independent review: Belluschi 1950, Willamina rose brick, nave/chancel 152x40ft 38ft high along E, 10in glass blocks east nave wall only, chancel window 28x22ft south end east, wide-hipped narthex roof north on slender colonnade, copper angel doors under porch, 58ft slender copper spire on square cupola+cross at roof break, 2-story parish hall 33x99ft north arm wood upper/ribbon windows",
  "Footprint 1095m2 matches church+hall merged volumes; modelled as one complex"],
 ["Merged church+hall footprint rooted; distinct nave/narthex/hall roofs approximated as prisms inside footprint; independent review reversed chancel S/doors+spire N (was reversed), split single roof into three, slender copper spire+cross",
  "Render1/2 iteration in README.md"],
 materials=[{"kind":"nominationText","cache":"conflation/oregon/cache/96000169-Text.pdf"},{"kind":"nominationPhotos","cache":"conflation/oregon/cache/96000169-Photos.pdf"}],
 mismatch="merged church+education-hall footprint; distinct roofs approximated within it",
 az=AZ,height_note="Text: 38ft=11.6m nave roof, spire 58ft=17.7m + cross to 18.85; Overture heightM 4.04 contradicted")

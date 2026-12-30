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
 {'gersId':'c394f3f2-5c9b-4c38-8901-acc71dd201de','version':2,
  'outline':[[-123.2622655,44.5637201],[-123.2622713,44.5637084],[-123.2620151,44.5636437],[-123.2619372,44.5638001],[-123.2618824,44.5639102],[-123.2621386,44.563975],[-123.2622655,44.5637201]]},
]
footprints.use(FOOTPRINTS, name='Whiteside Theatre')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="09000060"; AZ=340  # render1 showed rear/west; flip to cream front+marquee
# INDEPENDENT REVIEW: nomination Text cache read (Photos cache is a .bad PNG
# placeholder, not digitized - labelled substitute, not photo-reviewed).
# 1922 Italian Renaissance, 70x100ft, cream pressed-concrete-brick front, cast
# stone/plaster ornament, lattice cornice, central cartouche/mask over central
# arch, end masks, arched art-glass w/ keystones, basket-weave panels, 1950 neon
# marquee replacing flat marquee, 6 pr entrance doors, west red-brick elevation
# w/ exit/stage doors. NOT photo-reviewed (substitute photos not viewed).
b=B(REF,wall=(0.58,0.30,0.22),roof=(0.35,0.32,0.30),trim=(0.88,0.82,0.68),accent=(0.16,0.35,0.38))
b.colors["cream"]=(0.87,0.80,0.64); b.colors["neon"]=(0.75,0.18,0.20)
b.colors["basket"]=(0.72,0.60,0.42); b.colors["rose"]=(0.45,0.25,0.25)
b.walls(12.2)                       # auditorium volume, footprint-rooted
b.flat_roof(12.2)
# cream front (edge1, south, 21.5m) overlay + cornice + parapet masks/cartouche
a,c=b.edges()[1]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
b.box("cream",mx-n[0]*0.04,my-n[1]*0.04,0,10.6,L,0.08,yaw=yaw)  # render2: overlay swallowed panels
b.box("trim",mx+n[0]*0.22,my+n[1]*0.22,10.6,11.15,L+0.3,0.45,yaw=yaw)  # cornice
for t in (0.06,0.5,0.94):           # end masks + central cartouche
    x,y=a[0]+(c[0]-a[0])*t+n[0]*0.35,a[1]+(c[1]-a[1])*t+n[1]*0.35
    b.box("trim",x,y,11.15,11.85,1.1 if t!=0.5 else 1.7,0.35,yaw=yaw)
panels(b,1,5,6.2,9.4,w=1.7,arch=True)          # arched art-glass upper
panels(b,1,6,0,3.4,w=1.5,doors=range(6))       # six pairs entrance doors
for t in (0.16,0.84):               # basket-weave panels below end masks
    x,y=a[0]+(c[0]-a[0])*t+n[0]*0.30,a[1]+(c[1]-a[1])*t+n[1]*0.30
    b.box("basket",x,y,9.7,10.5,2.2,0.18,yaw=yaw)
# central decorative arch framing middle 3 arched windows (nomination)
for dt in (-4.6,4.6):
    b.box("trim",mx+math.cos(yaw)*dt+n[0]*0.18,my+math.sin(yaw)*dt+n[1]*0.18,5.6,9.9,0.45,0.22,yaw=yaw)
b.box("trim",mx+n[0]*0.18,my+n[1]*0.18,9.65,10.05,9.6,0.22,yaw=yaw)
# recessed entry box office (rose tile) between 3+3 door pairs, under marquee
b.box("rose",mx+n[0]*0.8,my+n[1]*0.8,0,2.65,1.9,1.25,yaw=yaw)
# 1950 neon marquee SPANS front (nomination), red/aqua/white streamline
b.box("accent",mx+n[0]*1.7,my+n[1]*1.7,3.7,4.55,L-0.6,3.4,yaw=yaw)
b.box("neon",mx+n[0]*3.42,my+n[1]*3.42,3.75,4.5,L-0.6,0.12,yaw=yaw)
b.box("trim",mx+n[0]*3.42,my+n[1]*3.42,4.5,4.72,L-0.6,0.12,yaw=yaw)
# vertical blade at SW CORNER (nomination), projecting perpendicular, bottom
# in line with middle of marquee - was wrongly centred over central window
bx,by=a[0]+(c[0]-a[0])*0.035+n[0]*1.05,a[1]+(c[1]-a[1])*0.035+n[1]*1.05
b.box("neon",bx,by,4.1,10.2,2.1,0.32,yaw=yaw+math.pi/2)
b.box("trim",bx,by,10.2,10.55,2.3,0.42,yaw=yaw+math.pi/2)
# west red-brick elevation (edge5): exit doors + sparse windows; east/rear sparse
panels(b,5,4,4.6,7.6,w=1.0); panels(b,5,3,0,2.6,w=1.4,doors=range(3))
panels(b,2,3,4.6,7.6,w=1.0); panels(b,4,4,5.0,8.0,w=1.0)
# west iron fire escape (nomination): two dark landings on edge5
a5,c5=b.edges()[5]; n5,L5=b.outward(a5,c5); yaw5=math.atan2(c5[1]-a5[1],c5[0]-a5[0])
for t5,h5 in [(0.62,4.4),(0.78,7.4)]:
    x5,y5=a5[0]+(c5[0]-a5[0])*t5+n5[0]*0.55,a5[1]+(c5[1]-a5[1])*t5+n5[1]*0.55
    b.box("accent",x5,y5,h5,h5+0.14,3.2,1.1,yaw=yaw5)
finish(b,10.6,12.2,
 ["Nomination Text cache read in independent review (Photos not digitized: cache is .bad PNG placeholder, NOT photo-reviewed): 1922 Italian Renaissance 70ft Madison x 100ft Fourth, buff-brick south front, lattice cornice, central cartouche/mask over large brick arch with 3 arched windows, end masks, basket-weave panels ending in casement pairs, side arched windows, recessed entry 3+3 door pairs flanking rose-tile box office, 1950 streamline neon marquee spanning front, vertical blade at SW corner, west exit/stage doors + iron fire escape",
  "Footprint 21.5x~30m matches 70x100ft; south edge taken as Madison front"],
 ["Photos not digitized (.bad placeholder) - ornament simplified, heights estimated (auditorium 12.2m, front cornice 10.6m); independent review moved blade centre->SW corner, widened marquee to span front, added box office/central arch frame/fire escape, basket panels buff not teal",
  "Render1/2 iteration recorded in README.md"],
 materials=[{"kind":"nominationText","cache":"conflation/oregon/cache/09000060-Text.pdf"},{"kind":"nominationPhotos","cache":"conflation/oregon/cache/09000060-Photos.pdf.bad","note":"not digitized, PNG placeholder; not photo-reviewed"}],
 az=AZ,height_note="Estimated from theatre volume/front description; Overture floors=4, no heightM")

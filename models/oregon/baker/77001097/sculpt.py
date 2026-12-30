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
 {'gersId':'e449648e-a32b-4864-a654-83f1a1c21d81','version':2,
  'outline':[[-117.8254338,44.78156],[-117.8256679,44.7815598],[-117.8256679,44.7815092],[-117.8257001,44.7815092],[-117.8257,44.781429],[-117.8256999,44.7813261],[-117.8256661,44.7813261],[-117.825666,44.7812797],[-117.8254274,44.7812799],[-117.8254273,44.7812417],[-117.8249321,44.7812421],[-117.8249326,44.7815378],[-117.8254338,44.7815374],[-117.8254338,44.78156]]},
]
footprints.use(FOOTPRINTS, name='Baker Municipal Natatorium')
from _oregon_helpers import panels, band, T
import _oregon_tranche1_helpers as H
from _oregon_finish import finish
REF="77001097"; AZ=215
# Evidence: 1920 timber-frame 2-story red-orange brick, 100x200ft, modified
# cruciform: short cross arms at west entrance end, pool stem east, 1-story
# unit along south stem; central recessed double piazza, triangular-arched
# 2-story portal, concrete hood echoing parapet; circular vents in rear/gable
# ends; wide piers, paired 6/6 double-hung bays, recessed spandrels, concrete
# foundation/sills/2nd-lintel belt course/copings; Jacobethan raised gable caps.
# Photos: NW + west + NE views, brick, steep gables, central west portal.
b=B(REF,wall=(0.60,0.31,0.21),roof=(0.42,0.44,0.45),trim=(0.83,0.80,0.73),accent=(0.25,0.18,0.14))
b.colors["brick"]=(0.60,0.31,0.21); b.colors["stone"]=(0.70,0.68,0.62)
# INDEP iter3: main 2-story walls exclude 1-story south strip (y<-15.6, stem);
# full-footprint extrusion made south unit 2-story. Bands on main outline only.
_main=[[4.0,15.3],[-14.5,15.3],[-14.5,9.7],[-17.0,9.7],[-17.0,-10.5],[-14.3,-10.5],[-14.3,-15.7],[43.7,-15.7],[43.6,12.9],[4.0,12.8]]
b.walls(7.2,mat="brick",pts=_main)
_orig=b.pts; b.pts=_main
band(b,0,0.65,"stone",0.10)            # exposed concrete foundation
band(b,3.55,3.85,"trim",0.07)          # recessed spandrel / sill course
band(b,6.75,7.05,"trim",0.10)          # 2nd-lintel continuous belt course
band(b,7.2,7.45,"trim",0.14)           # wall coping
b.pts=_orig
# roofs: pool stem (east rect) ridge E-W; west cross wing ridge N-S
H.gable_prism(b,24.1,-3.45,39.4,32.9,7.35,11.2,axis="x",over=0.35,gable_mat="brick")
H.gable_prism(b,-6.4,-0.15,21.4,31.2,7.35,10.8,axis="y",over=0.35,gable_mat="brick")
# single-story south unit along pool stem (text 20ft wide): brick box + shed roof
b.box("brick",24.15,-17.75,0,3.9,39.1,4.3)
b.box("roof",24.15,-17.85,3.9,4.15,39.6,4.8)
b.box("trim",24.15,-19.95,3.55,3.85,39.4,0.25)  # south coping
# paired-window bays between wide piers, two tiers
for idx,count,w in [(11,8,1.7),(9,8,1.7),(0,4,1.5),(7,4,1.5),(10,6,1.6),(3,2,1.4),(4,2,1.4)]:
    panels(b,idx,count,1.15,3.45 if idx!=9 else 3.15,w=w)
    if idx!=9: panels(b,idx,count,4.35,6.65,w=w)
# piers on long elevations
for idx,count in [(11,8),(0,4),(7,4)]:  # INDEP: no full-height piers on 1-story south unit
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for k in range(count+1):
        t=k/count; x=a[0]+(c[0]-a[0])*t; y=a[1]+(c[1]-a[1])*t
        b.box("brick",x+n[0]*0.10,y+n[1]*0.10,0.65,7.2,0.65,0.22,yaw=yaw)
# west triangular-arched portal / recessed double piazza (centre of west face)
b.box("trim",-17.12,0,0,6.1,0.35,5.6)          # concrete hood frame
b.box("accent",-17.30,0,0,5.6,0.35,4.7)        # recessed dark portal
b.tri("trim",[-17.55,6.1,2.9],[-17.55,6.1,-2.9],[-17.55,8.7,0])  # triangular hood/parapet, west plane
b.tri("accent",[-17.62,6.05,2.2],[-17.62,6.05,-2.2],[-17.62,8.0,0])
b.box("door",-17.45,-1.1,0,3.1,0.2,1.5); b.box("door",-17.45,1.1,0,3.1,0.2,1.5)
b.box("trim",-17.45,0,3.25,3.55,0.25,4.7)      # piazza balcony rail band
for yy in (-2.2,2.2): b.box("trim",-17.45,yy,0,5.6,0.35,0.35)
# circular vents in gable ends (east, north/south cross arms) as octagon fans
def vent(cx,cy,h,plane):
    pts=[]
    for i in range(8):
        a=2*math.pi*i/8; u,v=0.75*math.cos(a),h+0.75*math.sin(a)
        pts.append([cx,h+v-h,-(cy+u)] if plane=="x" else [cx+u,v,-cy])
    cen=[cx,h,-cy]
    for i in range(8): b.tri("accent",cen,pts[i],pts[(i+1)%8])
vent(43.85,-3.45,8.9,"x"); vent(-6.4,15.45,8.7,"y"); vent(-6.4,-15.75,8.7,"y")
# raised gable cap blocks at peaks (Jacobethan caps, text)
for x,y in [(43.7,-3.45),(-17.0,0),(-6.4,15.3),(-6.4,-15.6)]:
    b.box("brick",x,y,10.2,11.0,0.8,0.8)
finish(b,7.2,11.0,
 ["Text: 1920 2-story red-orange brick 100x200ft modified cruciform, west cross arms/entrance, east pool stem, 1-story south unit; recessed double piazza, triangular-arched 2-story portal w/ concrete hood echoing parapet; circular gable vents; wide piers, paired 6/6 bays, recessed spandrels, concrete foundation/belt course/copings, raised gable caps",
  "Photos viewed: NW/west/NE exteriors + interior pool; steep cross gables, central west portal, regular paired bays"],
 ["Overture heightM 7.08 treated as eave-ish; ridge/caps from 2-story text+photo proportions (labelled inference)",
  "Render1: roof slabs read too pale/shallow, caps floated, portal triangle misplaced - darkened/steepened roofs, brick caps, portal triangle in west plane. South 1-story unit modelled as shed-roof strip on stem south edge; exact depth inferred from footprint step"],
 az=AZ,height_note="Overture 7.08m ~eave; total 11.0m caps from text/photo proportions")

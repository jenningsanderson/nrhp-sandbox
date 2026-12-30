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
 {'gersId':'845b3c4d-ca69-4c32-b281-7c1027eee106','version':2,
  'outline':[[-121.1289503,44.6338563],[-121.1289503,44.6336854],[-121.1287934,44.6336854],[-121.1287934,44.6338563],[-121.1289503,44.6338563]]},
]
footprints.use(FOOTPRINTS, name='Jefferson County Courthouse')
from _oregon_helpers import panels
from _oregon_tranche1_helpers import band
from _oregon_finish import finish
REF="15000614"; AZ=305  # render1 az215 rear; az305 = photo SE front
# Evidence: Text S7 read - 1917 Classical Revival 2-story red-brick courthouse,
# ~42x62ft rectangle N-S axis, S main facade, raised concrete basement projecting
# (rusticated), English bond, brick quoins, intermediate cornice/dentil+soldier
# course, stepped parapet w/ concrete coping + center sign panels, deeply
# recessed arched entry w/ keystone, paired 1/1 sash flanking (diamond transoms
# 2nd floor, tripartite center above entry), E/W individual sash, N bricked arch
# + 20ft concrete vault addition projecting 8ft w/ metal shed roof, 6 entry steps.
# Photos PDF NOT digitized (1p placeholder); color photos embedded in Text PDF
# pp.31-36 VIEWED (S, SE, E/rear vault, W, jailhouse). Complex: contributing
# 1918 jailhouse 40ft N is separate, outside footprint - courthouse only, flagged.
# Footprint 12.4x18.9m matches 42x62ft. Edges: e0 W, e1 S front, e2 E, e3 N rear.
b=B(REF, wall=(0.58,0.30,0.22), roof=(0.42,0.40,0.38), trim=(0.78,0.62,0.50), accent=(0.48,0.24,0.18))
b.colors["conc"]=(0.62,0.60,0.56); b.colors["redmetal"]=(0.55,0.20,0.16); b.colors["sign"]=(0.30,0.24,0.20)
b.walls(1.15,mat="conc",pts=b._offset(0.14))       # raised rusticated basement
b.walls(8.35,1.0)                                  # red brick 2 stories
band(b,7.55,7.95,"accent",0.14)                    # intermediate cornice/dentil zone
band(b,8.35,8.85,"wall",0.06)                      # parapet
band(b,8.85,9.05,"redmetal",0.16)                  # red coping (photo)
b.flat_roof(8.45,overhang=-0.15)
# stepped parapet center, S facade e1 + sign panel
a,c=b.edges()[1]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mx,my=(a[0]+c[0])/2+n[0]*0.10,(a[1]+c[1])/2+n[1]*0.10
b.box("wall",mx,my,8.8,9.55,4.6,0.35,yaw=yaw); b.box("redmetal",mx,my,9.55,9.75,4.9,0.5,yaw=yaw)
b.box("sign",mx+n[0]*0.22,my+n[1]*0.22,8.95,9.45,3.4,0.10,yaw=yaw)
for _t in (0.20,0.80):  # stepped parapet intermediate steps (photo), not centre block only
    _sx,_sy=a[0]+(c[0]-a[0])*_t+n[0]*0.10,a[1]+(c[1]-a[1])*_t+n[1]*0.10
    b.box("wall",_sx,_sy,8.8,9.22,3.2,0.35,yaw=yaw); b.box("redmetal",_sx,_sy,9.22,9.38,3.5,0.5,yaw=yaw)
# quoins at 4 corners (light brick stacks)
# INDEPENDENT REVIEW fix: quoins are BRICK, near-flush (photo), not protruding
# pale log-cabin blocks; inset toward centroid, darker brick tone, smaller.
for (x,y) in b.pts:
    qx,qy=x+(b.cx-x)*0.035,y+(b.cy-y)*0.035
    for k in range(7): b.box("accent",qx,qy,1.35+k*1.02,1.85+k*1.02,0.46,0.46)
# S facade: arched recessed entry center, paired windows each side both floors,
# tripartite center 2nd floor
panels(b,1,1,0.05,4.15,w=2.3,mat="trim",arch=True,ts=[0.5])  # pale recessed arch (photo)
panels(b,1,1,0.05,3.35,w=1.15,doors=(0,),ts=[0.5])
for t in (0.43,0.57): panels(b,1,1,0.05,3.35,w=0.45,ts=[t])  # sidelights (text)
# INDEPENDENT REVIEW fix: paired windows are WIDE/shorter (photo), not tall slits
for t in (0.15,0.28,0.72,0.85):
    panels(b,1,1,1.70,3.95,w=1.05,ts=[t]); panels(b,1,1,5.30,7.20,w=1.05,ts=[t])
    panels(b,1,1,7.20,7.55,w=1.05,mat="glass",ts=[t])   # diamond transom hint
for t in (0.41,0.5,0.59): panels(b,1,1,5.30,7.20,w=1.0,ts=[t])
for t in (0.41,0.5,0.59): panels(b,1,1,7.20,7.55,w=1.0,mat="glass",ts=[t])
band(b,4.95,5.15,"trim",0.09)                      # sill course
# entry stairs (6) + ramp hint E side of front
for k in range(6):
    sx,sy=mx+n[0]*(0.7+k*0.34),my+n[1]*(0.7+k*0.34)
    b.box("conc",sx,sy,0,1.05-k*0.17,3.4,0.36,yaw=yaw)
# E/W facades: 4 upper + 3 lower individual sash (photo)
for idx in (0,2):
    panels(b,idx,4,5.30,7.20,w=1.15); panels(b,idx,3,1.70,3.95,w=1.15)
# N rear: bricked arch center + concrete vault addition projecting 2.4m, red shed roof
panels(b,3,1,1.2,4.2,w=1.6,mat="accent",arch=True,ts=[0.5])
a3,c3=b.edges()[3]; n3,L3=b.outward(a3,c3)
vx,vy=(a3[0]+c3[0])/2+n3[0]*1.2,(a3[1]+c3[1])/2+n3[1]*1.2
b.box("conc",vx,vy,0,3.3,6.1,2.5,yaw=math.atan2(c3[1]-a3[1],c3[0]-a3[0]))
b.box("redmetal",vx+n3[0]*0.25,vy+n3[1]*0.25,3.3,3.62,6.6,3.1,yaw=math.atan2(c3[1]-a3[1],c3[0]-a3[0]))
rec=record(REF)
mats=[{"kind":"nominationText","url":rec["nominationTextUrl"],"cache":f"conflation/oregon/cache/{REF}-Text.pdf","note":"Section 7 read; embedded color photos pp.31-36 viewed"},
 {"kind":"nominationPhotos","url":rec["nominationPhotosUrl"],"cache":f"conflation/oregon/cache/{REF}-Photos.pdf","note":"NOT digitized: 1-page placeholder; not photo-reviewed from this file"},
 {"kind":"substitute","url":"https://heritagedata.prd.state.or.us/historic/index.cfm?do=v.dsp_printRecord&resultDisplay=37974","note":"Oregon SHPO historic site record (labelled substitute)"},
 {"kind":"nrhpAsset","url":rec["nrhpUrl"]}]
finish(b,8.85,9.75,
 ["Text: 1917 Classical Revival 2-story red brick 42x62ft, raised concrete basement, quoins, dentil cornice, stepped parapet+sign panels, recessed arched entry, paired sash/diamond transoms/tripartite center, N vault addition",
  "Embedded Text-PDF color photos viewed: red brick/red coping, S paired windows, side sash rhythm, rear concrete vault w/ red shed roof; Photos PDF not digitized, SHPO substitute labelled",
  "Complex flagged: contributing 1918 jailhouse separate 40ft N, outside footprint - courthouse only modelled"],
 ["Jailhouse omitted (outside footprint, labelled); sign lettering not modeled; diamond glazing simplified to transom panels",
  "Height estimated from 2 stories+raised basement+parapet in photos; Overture 6.65m contradicted"],
 materials=mats, az=AZ,
 height_note="2 stories + raised basement + stepped parapet from text/photos ~9.75m; Overture heightM 6.65 rejected as underestimate")

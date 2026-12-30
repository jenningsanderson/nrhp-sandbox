#!/usr/bin/env python3
"""Smith, Jay Dayton, House (624 S. Sixth St., Las Vegas).
Evidence: Smith, Jay Dayton, House (1931, 624 S Sixth St). NPS Text + Photos 1-2 viewed: one story with basement frame dwelling 40x52 ft, low-pitched gabled + flat red-tile roof, irregular massing, central round tower with low conical red-tile roof + weather vane, asymmetrical white stucco facades, ogee-arched focal window front, round/pointed arches, wing walls, recessed covered porch/patio, carport with round-arched vehicle passage + front gable + false chimney, detached single-bay stucco garage rear (contributing, inside merged footprint, modelled as small rear block), canted bay + chimney north.
MATCH: ACCEPT top with merged-footprint flag: score 90.0 point-in, but 748.8 m2 outline spans house+garage+carport+wing walls on three lots (documented house only 40x52 ft=193 m2); next candidate 28.6 m away fails <=25 m rule. Modelled documented house/tower/carport/garage inside merged outline; footprint fit low, anchor unverified.
Frame u at -28 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000077"; NAME='Smith, Jay Dayton, House'; GERS="8bc02082-1267-42a2-9856-af2c5bae7940"
ANG=-28; EAVE=3.8; TOTAL=7.0
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.62, 0.28, 0.18, 1]; ACCENT=[0.3, 0.24, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-115.14501858000001, 36.161004250000005)
FOOTPRINTS=[
 {'gersId': '8bc02082-1267-42a2-9856-af2c5bae7940', 'version': 4, 'outline': [[-115.1448186, 36.1610509], [-115.1450338, 36.1611424], [-115.1450576, 36.1611047], [-115.1451078, 36.161029], [-115.1451866, 36.1610625], [-115.1452773, 36.1609236], [-115.1450305, 36.1608187], [-115.1449406, 36.1609565], [-115.1448933, 36.1609364], [-115.1448397, 36.1610178], [-115.1448186, 36.1610509]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000008fb63bb544c95cc0e53ede509d14424022f4d83b48c95cc0deff6c50a01442405202ac9f48c95cc0afdd2c149f14424040d9397249c95cc0925a28999c14424051b4bcbc4ac95cc0560e2db29d1442407a1629394cc95cc0c993ff24991442400b9b012e48c95cc0e98a08b5951442403537f0b446c95cc010cafb389a144240363a8cee45c95cc0345e5f909914424066aabb0d45c95cc07589343b9c1442408fb63bb544c95cc0e53ede509d144240",-115.14501858000001,36.161004250000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat)
    s.box(-7.0,9.0,-8.0,8.0,0,0.45,mat='trim')
    s.walls(-6.0,6.0,-7.9,7.9,0.45,3.8)  # 40x52 ft house approx (12x15.8 m)
    s.roof_gable(-6.0,2.0,-7.9,7.9,3.8,5.25,axis='v',over=0.45)  # low-pitched front gable (stage-5: red roof less dominant)
    s.box(2.0,6.2,-8.1,8.1,3.8,4.05,mat='wall')  # rear flat roof behind tile parapet
    s.band(2.0,6.2,-8.1,8.1,3.95,4.22,mat='roof',off=0.05)
    s.cyl(-3.2,-5.2,1.7,0.45,5.0,seg=14)  # central round tower
    s.cone(-3.2,-5.2,2.05,5.0,6.7,seg=14)
    s.walls(-6.0,-1.0,7.9,11.5,0.45,3.2,sides='NESW')  # carport massing
    s.roof_gable(-6.0,-1.0,7.9,11.5,3.2,4.6,axis='v',over=0.35)
    s.walls(7.5,12.5,-4.0,2.0,0.45,3.1,sides='NESW')  # detached garage rear
    s.roof_hip(7.5,12.5,-4.0,2.0,3.1,3.9,1.8,over=0.3)
    W((-6.0,-7.9),(6.0,-7.9),[0.5],1.7,0.9,3.3,'arch')  # ogee focal window approx as arch
    W((-6.0,-7.9),(6.0,-7.9),[0.16,0.84],1.05,1.1,2.9,'arch')
    W((-6.0,-7.9),(6.0,-7.9),[0.3],1.1,0.45,2.8,'door')
    W((6.0,-7.9),(6.0,7.9),[0.25,0.55,0.85],1.05,1.1,2.9)
    W((-6.0,7.9),(-6.0,-7.9),[0.3,0.7],1.05,1.1,2.9)
    W((-6.0,11.5),(-1.0,11.5),[0.5],3.0,0.45,2.9,'arch')  # carport vehicle arch
    W((12.5,-4.0),(12.5,2.0),[0.5],2.6,0.45,2.7,'door')  # garage doors
    s.chimney(4.8,7.6,3.4,5.6,0.8)  # north chimney
    s.chimney(-3.5,10.8,4.0,5.2,0.65)  # carport false chimney
    s.box(-3.32,-3.08,-5.32,-5.08,6.7,7.0,mat='accent')  # weather vane
    s.band(-6.0,6.0,-7.9,7.9,3.5,3.8,mat='trim',off=0.06)
    s.walls(-10.5,-6.0,-7.9,-7.55,0.45,2.6,sides='NS')  # wing wall

    # Stage-5 fix: documented 40x52 ft house kept inside the merged footprint
    # (merged flag retained), ogee focal window, round tower, arched carport.
    W((-6.0,-7.9),(6.0,-7.9),[0.5],1.25,2.55,3.65,'disc')  # ogee crown over focal arch
    s.box(-0.95,0.95,-8.08,-7.82,0.8,3.75,mat='trim')  # focal-window surround (behind arch glass line)
    W((-6.0,-7.9),(6.0,-7.9),[0.5],1.55,0.95,3.45,'arch')
    for v in (-6.9,-3.5):
        W((-3.2-1.7,v),(-3.2+1.7,v),[0.5],0.8,2.2,3.6,'arch')  # tower openings (approx faces)
    W((-6.0,11.5),(-1.0,11.5),[0.5],3.45,0.45,3.05,'arch')  # enlarged carport vehicle arch
    s.walls(-6.0,-1.0,11.15,11.5,0.45,3.35,sides='NS')  # carport arch face
    s.walls(6.0,9.5,-7.9,-7.55,0.45,2.6,sides='NS')  # second wing wall
    s.prism([(2.2,7.9),(5.2,7.9),(4.6,9.1),(2.8,9.1)],0.45,3.1,mat='wall',cap='roof')  # canted bay, N
    W((2.8,9.1),(4.6,9.1),[0.5],1.1,1.1,2.8)
    for u in (-5.2,-1.4): s.column(u,-8.35,0.45,3.15,0.13)  # recessed porch posts
    s.box(-5.6,-1.0,-8.55,-7.9,3.05,3.3,mat='roof')  # porch roof
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8 m, tower cone/vane 7.0 m, gable ridge ~5.8 m from photos; Overture height 7.34 m consistent with tower.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

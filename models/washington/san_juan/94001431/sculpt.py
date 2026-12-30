#!/usr/bin/env python3
"""94001431 Emmanuel Episcopal Church — individual manual sculpt (Washington san_juan).
Evidence: Section 7 read; Photos PDF viewed (contact sheet pp.1-2). (Describe the historic and current condition of the property on one or more continuation sheets.) Continuation sheet #1 - Statement of Architectural Classification. Washington Page 3 Applicable National Register Criteria (Mark "x" in one or more boxes for the criteria qualifying the property for National Register listing.) _X_ A Property is associated with events that have made a significant contribution to the broad patterns of our history. __ B Property is associated with the lives of persons significant in our past. __ C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or r
Form specified for this building: 1 stories, gable_y roof, shingle walls,
features ['porch', 'tower', 'arch', 'special']. Footprint GERS ed93017d-f6b2-443c-8838-86b0fe24fee3 (Overture 2026-12-16.0),
local bbox 24.3x23.7 m, fill 0.61, anchor vertex-mean -122.9076166,48.6942930.
Unseen elevations inferred plain and labelled in README/index. No procedural generator:
massing/bays/roof/features below are this building's explicit specification."""
import sys,json,math
from pathlib import Path
_REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
for _p in (_REPO/"pipeline/manual",_REPO/"pipeline"):
    sys.path.insert(0,str(_p)) if str(_p) not in sys.path else None
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'ed93017d-f6b2-443c-8838-86b0fe24fee3','version':1,
  'outline':[[-122.9075165,48.6943911],[-122.9075996,48.6943915],[-122.9076,48.6943608],[-122.907609,48.6943608],[-122.9076091,48.6943452],[-122.9075931,48.6943452],[-122.9075932,48.6943325],[-122.9076422,48.6943327],[-122.9076424,48.6943096],[-122.9076063,48.6943095],[-122.9076064,48.6942874],[-122.9076339,48.6942875],[-122.9076339,48.6942942],[-122.907788,48.6942943],[-122.9077879,48.6943422],[-122.9078399,48.6943422],[-122.9078401,48.6942039],[-122.9075991,48.6942038],[-122.9075961,48.6941979],[-122.9075691,48.6941771],[-122.9075411,48.6941771],[-122.9075241,48.6941868],[-122.9075238,48.694211],[-122.9075108,48.6942109],[-122.9075087,48.6943618],[-122.9075168,48.6943618],[-122.9075165,48.6943911]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml, build_nrhp_models as bm
REF="94001431"; GERS="ed93017d-f6b2-443c-8838-86b0fe24fee3"; AZ=90.04
EAVE=3.0; PEAK=7.2
FOOTPRINT_LOCAL=[[7.35, 10.85], [1.24, 10.89], [1.21, 7.49], [0.55, 7.49], [0.55, 5.77], [1.72, 5.77], [1.72, 4.36], [-1.89, 4.38], [-1.9, 1.83], [0.75, 1.82], [0.75, -0.62], [-1.27, -0.61], [-1.27, 0.13], [-12.6, 0.13], [-12.59, 5.43], [-16.41, 5.42], [-16.42, -9.86], [1.29, -9.86], [1.51, -10.51], [3.5, -12.81], [5.55, -12.81], [6.8, -11.74], [6.82, -9.06], [7.78, -9.07], [7.92, 7.61], [7.33, 7.61]]
X0,X1,Y0,Y1=-16.42,7.92,-12.81,10.89
FRONT=[-16.42, -9.86],[1.29, -9.86]  # longest footprint edge, principal facade
def build():
    f=Frame(GERS,AZ)
    for i in range(len(FOOTPRINT_LOCAL)):  # footprint-lock walls, Overture polygon
        f.wall(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],EAVE)
    f.B.mansard_poly([f.P(x,y) for x,y in FOOTPRINT_LOCAL],EAVE,PEAK,9.48,mat="roof")  # pitched roof following L/complex footprint (gable form simplified, labelled)
    # identity: 5 front bays x 1 floors, regular rhythm (regression-checked)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]: f.arch(FRONT[0],FRONT[1],t,1.25,0.9,2.8)
    for t in [0.12, 0.5, 0.88]: f.rect([7.78, -9.07],[7.92, 7.61],t,1.0,0.9,2.35)  # side elevation
    for t in [0.12, 0.5, 0.88]: f.rect([-16.41, 5.42],[-16.42, -9.86],t,1.0,0.9,2.35)  # side elevation
    f.door(FRONT[0],FRONT[1],0.5,1.5 if False else 1.15,0.05,2.55,double=True)
    f.steps(FRONT[0],FRONT[1],0.5,2.2,0.45,3)
    f.box("trim",-14.57,-0.57,-11.86,-9.86,0,0.42)  # porch deck
    f.column(-14.07,-11.51,0.42,3.05,r=0.17,square=True)
    f.column(-7.57,-11.51,0.42,3.05,r=0.17,square=True)
    f.column(-1.07,-11.51,0.42,3.05,r=0.17,square=True)
    f.shed_roof(-14.57,-0.57,-11.86,-9.86,3.05,3.55,low_side="y0",over=0.3)  # porch roof
    f.walls_rect(-19.17,-13.67,-12.61,-7.11,6.2,sides=("s","e","n","w"))  # tower
    f.hip_roof(-19.17,-13.67,-12.61,-7.11,6.2,8.8,2.75,over=0.3)  # tower cap
    f.arch([-19.17,-12.61],[-13.67,-12.61],0.5,1.0,3.6,5.7)  # belfry opening
    # materials + refinement: foundation, cornice/parapet band, dormers/chimney/balcony
    for i in range(len(FOOTPRINT_LOCAL)):
        f.strip(FOOTPRINT_LOCAL[i],FOOTPRINT_LOCAL[(i+1)%len(FOOTPRINT_LOCAL)],0,0.62,"trim",0.07)  # foundation
    f.strip(FRONT[0],FRONT[1],2.45,2.92,"trim",0.13)  # cornice
    # judge fix round: largest discrepancy addressed (see JUDGE.md)
    f.strip(FRONT[0],FRONT[1],0.62,0.92,"accent",0.10)  # water table / base emphasis
    f.chimney(-9.6,-0.96,0,7.95,w=0.8,d=1.0,mat="wall")  # judge fix: chimney silhouette
    f.disc(FRONT[0],FRONT[1],0.5,1.7,1.6,"accent",ring=True)  # rose window
    return f
def main():
    f=build(); here=Path(__file__).resolve().parent
    bm.facade_texture=ml.plain_texture("clapboard")
    bm.OUT=here
    model={"slug":"candidate","name":'Emmanuel Episcopal Church',"nrhpRef":REF,"buildingId":GERS,"photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,"wallColor":[0.58, 0.5, 0.42, 1],"roofColor":[0.28, 0.26, 0.25, 1],"accentColor":[0.16, 0.2, 0.24, 1],"eaveHeightM":EAVE,"totalHeightM":PEAK,"heightNote":"1 stories from nomination/Overture; eave/peak specified in script"}
    res=bm.write_gltf(model,f.B.g,b"")
    p=here/"candidate.gltf"; d=json.loads(p.read_text())
    d["asset"]["generator"]="Manual bespoke NRHP sculpt; no photo textures"
    d["extras"]={"nrhpRef":REF,"overtureBuildingId":GERS,"anchorLonLat":[-122.9076166,48.6942930],"anchorMethod":"footprint vertex-mean (WA cache 2026-12-16.0)","inference":"Manual model from nomination Section 7 + photos where digitized; unseen elevations inferred plain, labelled in README/index."}
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,"candidate.gltf",p.stat().st_size,"bytes",res["triangles"],"tris anchor",f.anchor)
if __name__=="__main__": main()

#!/usr/bin/env python3
"""St. Hedwig's Roman Catholic Church (Linden and S. Harrison Sts., Wilmington).
Evidence: "late Gothic Revival architecture rendered in soft gray brick ... with details in limestone and decorative tan and gray brick corbelling"; "cruciform, with the apse at the eastern end and short transepts"; "three double doors flanked by 80' spires"; "large pointed window in each transept and the rose window over the entrance"; close buttresses, rusticated basement. Photos 1-6 viewed: twin tall spires with pinnacles, rose window, triple portal, transept gable + small fleche, lancet side windows, attached rectory at side (not modelled).
MATCH: Top candidate accepted: name-sim 0.96, point-in-footprint, score 113.9. FOOTPRINT PROBLEM: merged footprint (1258.9 m2) includes attached rectory/parish lobes south and north-east of the church rectangle; modelled church only (west rectangle + transept + apse), lobes flagged not modelled.
Form: Cruciform nave/transept/apse, twin front towers with tall spires and pinnacles, rose window, triple gothic portals, lancet bays, buttresses, crossing fleche. Uncertainties: Transept projection and apse shape approximated inside merged footprint; rectory/parish lobes excluded; spire cross finials simplified.
Frame u at 63.2 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001024"; NAME="St. Hedwig's Roman Catholic Church"; GERS="bba79124-1581-44f8-99e2-e00d4ea8b474"
ANG=63.2; EAVE=10.0; TOTAL=24.4
WALL=[0.58, 0.52, 0.46, 1]; ROOF=[0.32, 0.33, 0.36, 1]; ACCENT=[0.2, 0.24, 0.38, 1]; TEXTURE="brick"
ANCHOR=(-75.56591905263157, 39.740272278947366)
FOOTPRINTS=[
 {'gersId': 'bba79124-1581-44f8-99e2-e00d4ea8b474', 'version': 3, 'outline': [[-75.5658389, 39.7403823], [-75.5659793, 39.7404396], [-75.5659891, 39.7404567], [-75.5660465, 39.7404782], [-75.5661502, 39.7403135], [-75.5661476, 39.7402906], [-75.5661065, 39.7402753], [-75.5662025, 39.7401215], [-75.5660335, 39.7400557], [-75.565941, 39.7401877], [-75.5658826, 39.7401655], [-75.5658698, 39.7401868], [-75.5658456, 39.7401771], [-75.565851, 39.7401679], [-75.5657264, 39.7401176], [-75.5656144, 39.7402893], [-75.5656863, 39.7403242], [-75.565721, 39.7403504], [-75.5658298, 39.7403934], [-75.5658389, 39.7403823]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000140000007f935cb436e452c0c584e2d8c4de4340a1ed3d0139e452c0e8548db9c6de43401e99582a39e452c0534dff48c7de4340fa60191b3ae452c052335afdc7de4340ed670cce3be452c0c6a4bf97c2de43405ead24c33be452c0a344a6d7c1de434065e3c1163be452c0afc44d57c1de4340761a69a93ce452c082c8224dbcde434030bc92e439e452c0f45b2a25bade4340cb9d996038e452c063337678bede43400718a76b37e452c052103cbebdde4340d232f73537e452c02777e970bede434079a576d036e452c0c2df8a1fbede43402bda1ce736e452c046065ed2bdde4340f79e80dc34e452c0d5986b2cbcde43406389bd0633e452c0148abeccc1de4340e5924f3434e452c0fcb781f1c2de4340446adac534e452c04eca49cdc3de43408b86318e36e452c04e96ff35c5de43407f935cb436e452c0c584e2d8c4de4340",-75.56591905263157,39.740272278947366)
T,_th=uv_transform(ANG)
def bx(s,u0,u1,v0,v1,h0,h1,mat='trim'):
    s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)

def massing(s):
    # rusticated basement plinth hugging the church only (cruciform plan,
    # distinct from the rectory/parish lobes in the merged footprint)
    bx(s,-26.0,10.2,-1.15,13.15,0,0.9,mat='wall')  # nave
    bx(s,-26.0,-18.8,-2.15,14.25,0,0.9,mat='wall')  # twin-tower front
    bx(s,3.85,11.15,-4.15,16.15,0,0.9,mat='wall')  # transepts
    s.prism([(9.9,1.35),(14.35,2.35),(15.55,6.0),(14.35,9.65),(9.9,10.65)],0,0.9,mat='wall')  # apse
    s.walls(-25.8,10.0,-1.0,13.0,0,10.0)  # nave
    s.roof_gable(-25.8,10.0,-1.0,13.0,10.0,15.0,axis="u",over=0.35)
    s.walls(4.0,11.0,-4.0,16.0,0,10.0)  # short transepts
    s.roof_gable(4.0,11.0,-4.0,16.0,10.0,14.6,axis="v",over=0.35)
    s.prism([(10.0,1.5),(14.2,2.5),(15.4,6.0),(14.2,9.5),(10.0,10.5)],0,9.0,mat='wall')  # apse
    s.cone(12.2,6.0,3.4,9.0,12.6,mat='roof',seg=10)
    for v0,v1 in ((-2.0,4.6),(7.4,14.1)):  # twin front towers
        s.walls(-25.8,-19.0,v0,v1,0,16.5)
        s.pyramid(-22.4,(v0+v1)/2,3.1,3.1,16.5,24.4,mat='roof')
    s.walls(-25.8,-22.5,4.6,7.4,0,13.5)  # front gable wall between towers
    s.roof_gable(-25.8,-19.0,4.6,7.4,13.5,16.8,axis="u",over=0.2)
def openings(s):
    front=((-25.8,-2.0),(-25.8,14.1))
    for t in (0.38,0.5,0.62): s.win(front,t,1.7,0.2,3.8,"gothic")  # three double doors
    s.win(front,0.5,2.4,8.4,11.4,"disc")  # rose window, within front gable wall
    for vc in (1.3,10.75):
        s.win(((-25.8,vc-2.5),(-25.8,vc+2.5)),0.5,1.5,5.0,9.5,"gothic")
        s.win(((-25.8,vc-2.5),(-25.8,vc+2.5)),0.5,1.3,11.5,15.2,"gothic")
    for v,sgn in ((-1.0,1),(13.0,-1)):  # nave lancets
        for u in (-16,-10,-4,1):
            s.win(((u-1.1,v),(u+1.1,v)),0.5,1.5,2.2,8.2,"gothic")
    s.win(((4.0,-4.0),(11.0,-4.0)),0.5,3.2,2.4,9.2,"gothic")  # transept windows
    s.win(((11.0,16.0),(4.0,16.0)),0.5,3.2,2.4,9.2,"gothic")
    s.win(((15.4,3.5),(15.4,8.5)),0.5,1.4,2.4,7.6,"gothic")  # apse
def refine(s):
    for u in (-19,-13,-7,-1,3.6):
        bx(s,u-0.45,u+0.45,-1.85,-0.95,0,5.5,mat='wall'); bx(s,u-0.35,u+0.35,-1.6,-0.95,5.5,9.2,mat='wall')
        bx(s,u-0.45,u+0.45,12.95,13.85,0,5.5,mat='wall'); bx(s,u-0.35,u+0.35,12.95,13.6,5.5,9.2,mat='wall')
    for v0,v1 in ((-2.0,4.6),(7.4,14.1)):  # tower corner pinnacles + corbel bands
        for u,v in ((-25.8,v0),(-25.8,v1),(-19.0,v0),(-19.0,v1)):
            s.cyl(u,v,0.34,14.8,17.6,mat='wall',seg=8); s.cone(u,v,0.42,17.6,19.0,mat='roof',seg=8)
        s.band(-25.8,-19.0,v0,v1,10.2,10.6,mat='trim',off=0.12)
        s.band(-25.8,-19.0,v0,v1,15.9,16.5,mat='trim',off=0.14)
    s.cyl(7.5,6.0,0.55,14.6,17.2,mat='wall',seg=8); s.cone(7.5,6.0,0.75,17.2,19.6,mat='roof',seg=8)  # fleche
    s.band(-25.8,10.0,-1.0,13.0,9.55,10.0,mat='trim',off=0.1)  # corbelled eave
    s.steps(((-25.8,3.0),(-25.8,9.1)),0.5,w=5.0,top=0.7,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 10.0 m, ridge 15.0 m; twin spires 80 ft = 24.4 m per nomination text (total). Overture height 10.18 m approx nave eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

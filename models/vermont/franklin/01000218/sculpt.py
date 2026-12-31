#!/usr/bin/env python3
"""St. George's Catholic Church (01000218), Bakersfield, Franklin County, VT.
Evidence: Rectangular 3x5-bay gable-front common-bond brick church, 2.5 stories, c.1840 Greek Revival remodelled Gothic Revival, standing-seam roof (Section 7).
Evidence: Wooden two-stage belfry with bellcast metal roof/cross; tall pointed-arch stained-glass side windows; rear 1.5-story hipped addition.
Evidence: Photo shows dark red church, white belfry, tall side windows and rear addition.
Match: confident: footprint 0.8m from NRHP point, plan matches church + rear addition. Chosen de66fee1-6d5d-45db-b2ae-53b3e5a9630a score 39.2 dist 0.8m.
Footprint problem: merged rectangle: rear addition modelled as lower west block inside footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 82.8 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.50 HELD): two-stage white belfry with bellcast roof and cross, rear hipped addition as its own lower mass, five tall side windows, dark-red brick."""
import sys
from pathlib import Path
REF="01000218"; NAME="St. George's Catholic Church"; GERS="de66fee1-6d5d-45db-b2ae-53b3e5a9630a"
ANG=82.8; EAVE=6.4; TOTAL=15.4
WALL=[0.44, 0.2, 0.16, 1]; ROOF=[0.5, 0.53, 0.55, 1]; ACCENT=[0.15, 0.17, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-72.800127625, 44.781663)
FOOTPRINTS=[
 {'gersId': 'de66fee1-6d5d-45db-b2ae-53b3e5a9630a', 'version': 2, 'outline': [[-72.8000557, 44.7815622], [-72.8000228, 44.781748], [-72.8001996, 44.7817638], [-72.8002324, 44.781578], [-72.8000557, 44.7815622]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009e9ed21c343352c01965ec3a0a6446407a83d492333352c051db8651106446406d116278363352c02d1911d610644640c6ccf401373352c0f5a276bf0a6446409e9ed21c343352c01965ec3a0a644640",-72.800127625,44.781663)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-5.5,10.4,-7.0,7.0,0,6.4)  # church body only
    s.roof_gable(-5.5,10.4,-7.0,7.0,6.4,10.1,axis='u')
    s.walls(-10.4,-5.5,-6.2,6.2,0,4.6,mat='trim')  # rear 1.5-story addition, own mass
    s.roof_hip(-10.4,-5.5,-6.2,6.2,4.6,6.6,1.5)
    W(((-5.5,-7.0),(10.4,-7.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.2,1.1,5.8,'gothic')  # five tall side windows
    W(((10.4,7.0),(-5.5,7.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.2,1.1,5.8,'gothic')
    W(((-5.5,7.0),(-5.5,-7.0)),[0.167, 0.5, 0.833],1.15,1.2,5.6,'gothic')
    W(((10.4,-7.0),(10.4,7.0)),[0.167, 0.5, 0.833],1.15,1.2,5.6,'gothic')
    W(((-10.4,-6.2),(-5.5,-6.2)),[0.3, 0.7],1.05,1.0,3.6,'rect')
    W(((-5.5,6.2),(-10.4,6.2)),[0.3, 0.7],1.05,1.0,3.6,'rect')
    W(((-10.4,6.2),(-10.4,-6.2)),[0.3, 0.7],1.05,1.0,3.6,'rect')
    s.win(((10.4,-7.0),(10.4,7.0)),0.5,1.25,0.25,2.85,'door')
    # wooden two-stage white belfry, bellcast metal roof, cross
    s.box(7.8,10.4,-1.8,1.8,0,8.2,mat='trim'); s.box(8.15,10.05,-1.45,1.45,8.2,10.7,mat='trim')
    s.cone(9.1,0,2.05,10.7,12.3,mat='roof',seg=8)  # bellcast flare
    s.cone(9.1,0,1.25,12.3,14.3,mat='roof',seg=8)
    s.box(9.02,9.18,-0.08,0.08,14.3,15.4,mat='trim'); s.box(8.78,9.42,-0.08,0.08,14.75,14.91,mat='trim')  # cross
    s.win(((10.4,-7.0),(10.4,7.0)),0.5,1.7,0.3,3.2,'door')
    for seg in (((10.05,-1.45),(10.05,1.45)),((8.15,1.45),(8.15,-1.45)),((8.15,-1.45),(10.05,-1.45)),((10.05,1.45),(8.15,1.45))):
        s.win(seg,0.5,0.95,8.7,10.35,'arch')  # belfry openings, four faces
    s.band(-5.5,10.4,-7.0,7.0,6.0,6.4,mat='trim',off=0.08); s.chimney(-3,3.5,8.6,10.6,w=0.7,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 10.1m/belfry 14.5m; Overture height 10.1m matches ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

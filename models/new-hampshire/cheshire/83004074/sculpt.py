#!/usr/bin/env python3
"""Robbe, James, Jr., House (83004074), Old Peterborough Rd. Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory description/history) + Photos PDF viewed in cache-cheshire-8. 1825 1-1/2-story central-chimney Cape, clapboard 5-bay facade, narrow 9/6 windows, facing southeast, raised grass terrace/rubble retaining wall in front; long ell (once shed, closed in) connects to 1976 board-sided 2-story garage with built-in greenhouse; separate 2-story garage east and gambrel shed not modelled. Photo: cape left with central chimney, lower ell/greenhouse centre-right behind stone wall.
MATCH: ASSUMPTIVE identity_held: nearest 5df267b1 147.2m2 dist33.9m score6.1, only candidate within 234m; elongated outline converges with cape+long ell/greenhouse merged, separate east garage excluded. 25-50m band justified by isolation + form convergence, no name/address in footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 30.4deg from east, front facade at -v unless noted in build comments.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004074"; NAME='Robbe, James, Jr., House'; GERS="5df267b1-af67-403f-8988-50a19fec0896"
ANG=30.4; EAVE=3.4; TOTAL=6.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.52, 0.5, 0.46, 1]; TEXTURE="clapboard"
ANCHOR=(-71.9997212,42.8920207)
FOOTPRINTS=[
 {'gersId': '5df267b1-af67-403f-8988-50a19fec0896', 'version': 4, 'outline': [[-71.9995826, 42.8920212], [-71.9996344, 42.8921015], [-71.9997857, 42.8920492], [-71.9997572, 42.892005], [-71.9997953, 42.8919918], [-71.999772, 42.8919557], [-71.9995826, 42.8920212]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a4294c29f9ff51c05aab2cc02d72454039fd8f02faff51c0359bc761307245408b20297dfcff51c024360eab2e724540327c9f05fcff51c02a6f47382d724540730c6da5fcff51c06ca68cc92c72454037ddb243fcff51c08a7db89a2b724540a4294c29f9ff51c05aab2cc02d724540",-71.9997212,42.8920207)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: split long ell into low connector + documented 2-story board-sided garage/greenhouse
    s.walls(-7,2,-4,4,0,3.4)
    s.roof_gable(-7,2,-4,4,3.4,6.0,axis='u')
    s.walls(2,5.5,-2.8,2.8,0,2.6,mat='trim')  # low closed-in ell connector
    s.roof_gable(2,5.5,-2.8,2.8,2.6,4.0,axis='u')
    s.walls(5.5,10.4,-3.2,3.2,0,5.2,mat='trim')  # 1976 2-story board-sided garage
    s.roof_gable(5.5,10.4,-3.2,3.2,5.2,6.8,axis='u')
    F=((-7,-4),(2,-4)); Bk=((2,4),(-7,4))
    for t in (0.12,0.31,0.69,0.88): s.win(F,t,0.8,0.9,2.7,mat='roof'); s.win(Bk,t,0.8,0.9,2.7,mat='roof')
    s.win(F,0.5,1.05,0.15,2.55,'door')
    for t in (0.35,0.65): s.win(((-7,4),(-7,-4)),t,0.8,0.9,2.7,mat='roof'); s.win(((-7,4),(-7,-4)),t,0.7,3.9,5.0,mat='roof')
    for u in (3.0,4.5): s.win(((2,-2.8),(5.5,-2.8)),(u-2)/3.5,0.85,0.8,2.3,mat='roof')  # ell windows, regular
    # built-in greenhouse: three tall regular glazed panes on garage front, upper board-story windows above
    for u in (6.4,7.95,9.5):
        s.win(((5.5,-3.2),(10.4,-3.2)),(u-5.5)/4.9,1.15,0.55,2.65,mat='roof')
        s.win(((5.5,-3.2),(10.4,-3.2)),(u-5.5)/4.9,0.85,3.5,4.8,mat='roof')
    s.win(((10.4,-3.2),(10.4,3.2)),0.5,2.2,0.2,2.6,'door')  # garage door, east gable end
    s.win(((10.4,-3.2),(10.4,3.2)),0.5,0.8,3.6,4.9,mat='roof')
    s.chimney(-2.5,0,5.2,6.7,w=1.0,mat='accent')
    s.band(-7,2,-4,4,0,0.45,mat='accent',off=0.05)  # stone foundation (accent now stone grey)
    s.box(-7.5,2.5,-5.4,-5.0,0,0.9,mat='accent')  # rubble terrace retaining wall, stone grey
    s.box(-7.6,2.6,-5.5,-4.9,0.9,1.02,mat='trim')  # stone cap course
    for u in (-6,-4,-2,0,1.8): s.box(u-0.06,u+0.06,-5.46,-5.4,0.05,0.85,mat='roof')  # rubble joints
    s.steps(((-7,-4),(2,-4)),0.5,w=1.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.0m from nomination storeys + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

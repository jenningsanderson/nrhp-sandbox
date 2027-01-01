#!/usr/bin/env python3
"""Stewart, Charles B., Ranch House (Off UT 35, Woodland).
Evidence: 1918-19 Charles B. Stewart Ranch House: 50-foot-square one-story log house, concrete foundation, pyramid roof over central section surrounded on three sides by enclosed porches with gentler-pitched roof extensions, north/east porch sections screened, west/east sections enclosed as bedrooms/kitchen, whole pine logs lap-notched, rows of adjoining screened windows spanning porch sections. Photos p.1 viewed (northeast corner). Section 7 read.
MATCH: Top candidate score 34.8, margin 34.8, 236 m2 vs 50 ft square = 232 m2 exact size convergence, 5.2 m. Confident.
Frame u at -31 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="85001137"; NAME='Stewart, Charles B., Ranch House'; GERS="1bdfafae-4fd2-4781-84ed-11425e5eb80f"
ANG=-31; EAVE=3.2; TOTAL=6.4
WALL=[0.46, 0.35, 0.25, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.85, 0.82, 0.74, 1]; TEXTURE="clapboard"
ANCHOR=(-111.126200475, 40.579974575)
FOOTPRINTS=[
 {'gersId': '1bdfafae-4fd2-4781-84ed-11425e5eb80f', 'version': 2, 'outline': [[-111.1260737, 40.5799933], [-111.1262359, 40.5800689], [-111.1263272, 40.5799558], [-111.1261651, 40.5798803], [-111.1260737, 40.5799933]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b0986c9711c85bc016b36f383d4a44403185bd3f14c85bc09e769db23f4a44401926aebe15c85bc01110ddfd3b4a44406199c81613c85bc01e0c8684394a4440b0986c9711c85bc016b36f383d4a4440",-111.126200475,40.579974575)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.45,mat='trim')
    s.walls(U0,U1,V0,V1,0.45,3.2)
    s.pyramid(CU,CV,Wd/2-1.7,Dp/2-1.7,4.05,6.55)
    s.roof_hip(U0,U1,V1-2.3,V1+0.3,3.2,4.15,1.0,over=0.25)
    s.roof_hip(U1-2.3,U1+0.3,V0,V1,3.2,4.15,1.0,over=0.25)
    s.roof_hip(U0-0.3,U0+2.3,V0,V1,3.2,4.15,1.0,over=0.25)
    s.band(U0+2.0,U1-2.0,V0+2.0,V1-2.0,3.85,4.12,mat='trim',off=0.1)
    W((U0,V1),(U1,V1),[0.5],1.1,0.45,2.6,'door')
    W((U0,V1),(U1,V1),[0.1,0.22,0.34,0.66,0.78,0.9],0.9,1.1,2.55)
    W((U1,V0),(U1,V1),[0.15,0.3,0.45,0.6,0.85],0.9,1.1,2.55)
    W((U0,V0),(U0,V1),[0.25,0.5,0.75],0.95,1.0,2.5)
    W((U0,V0),(U1,V0),[0.25,0.5,0.75],0.95,1.0,2.5)
    for i in range(6): s.band(U0,U1,V0,V1,0.65+i*0.42,0.78+i*0.42,mat='accent',off=0.03)
    s.band(U0,U1,V0,V1,2.95,3.25,mat='trim',off=0.09)
    s.chimney(CU,CV,5.2,7.0,0.9,mat='trim')
    s.steps(((U0,V1),(U1,V1)),0.5,w=1.9,top=0.45,n=3)

    # stage-5: screened vs enclosed porch differentiation
    s.walls(U0,U1,V1-0.12,V1+0.05,2.62,3.2,mat='accent',sides='N')
    s.walls(U1-0.12,U1+0.05,V0,V1,2.62,3.2,mat='accent',sides='E')
    for t in (0.06,0.28,0.5,0.72,0.94):
        s.box(U0+Wd*t-0.11,U0+Wd*t+0.11,V1-0.08,V1+0.14,0.45,3.2,mat='trim')
        s.box(U1-0.08,U1+0.14,V0+Dp*t-0.11,V0+Dp*t+0.11,0.45,3.2,mat='trim')
    s.walls(U0,U1,V0-0.05,V0+0.12,0.45,1.05,mat='trim',sides='S')
    s.walls(U0-0.05,U0+0.12,V0,V1,0.45,1.05,mat='trim',sides='W')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.2/pyramid top 6.4 m one-story 50 ft square; Overture height 4.63 m roof mean.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

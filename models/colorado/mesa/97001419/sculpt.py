#!/usr/bin/env python3
"""Phillips, Harry and Lilly, House (97001419), 798 N. Mesa St., Fruita, Colorado.
Evidence: Section 7 + Photo 1 viewed: Phillips two-story ornamental rockfaced concrete block 52x22ft intersecting gables central hip, hipped wraparound porch south diagonal corners stairs, bay protrusions gabled diamond lead glass, six gables returns boxed eaves corbelled brick chimney.
MATCH: assumptive nearest score28 dist12m 283m2 oversize incl porch; flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.1deg, W=25.1m D=12.6m centred CU=0.78 CV=-1.47 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="97001419"; NAME='Phillips, Harry and Lilly, House'; GERS="f48da517-6019-4150-a8cb-54390d6c8063"
ANG=-0.1; EAVE=6.8; TOTAL=10.2; W=25.1; D=12.6; CU=0.78; CV=-1.47
WALL=[0.78, 0.7, 0.6, 1]; ROOF=[0.46, 0.42, 0.38, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='concrete-block'
ANCHOR=(-108.73335039375,39.172575306249996)
FOOTPRINTS=[
 {'gersId': 'f48da517-6019-4150-a8cb-54390d6c8063', 'version': 2, 'outline': [[-108.733483, 39.1725054], [-108.7332369, 39.1725051], [-108.7332368, 39.1725157], [-108.7331962, 39.1725157], [-108.7331961, 39.172599], [-108.7332331, 39.1725991], [-108.7332331, 39.1726077], [-108.733321, 39.1726078], [-108.733321, 39.1726188], [-108.7333817, 39.1726189], [-108.7333817, 39.1726107], [-108.7334648, 39.1726108], [-108.7334649, 39.1725942], [-108.7334865, 39.1725942], [-108.7334866, 39.1725509], [-108.7334829, 39.1725509], [-108.733483, 39.1725054]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000024BAE62F12E5BC013B12DA8149643401B6E765AED2E5BC05572A9A514964340510E0B5AED2E5BC0F5C594FE149643404B23C1AFEC2E5BC0F5C594FE1496434081C355AFEC2E5BC041295AB9179643401036864AED2E5BC0D6E830BA179643401036864AED2E5BC0D644550218964340151E34BBEE2E5BC06B042C0318964340151E34BBEE2E5BC05F56725F18964340083FCCB9EF2E5BC0F415496018964340083FCCB9EF2E5BC047B87F1B1896434019315816F12E5BC0DC77561C18964340E490C316F12E5BC0593D169117964340AE635C71F12E5BC0593D16911796434079C3C771F12E5BC09B32DC251696434037EB4262F12E5BC09B32DC2516964340024BAE62F12E5BC013B12DA814964340",-108.73335039375,39.172575306249996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,3.6,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.85), (4.4, 6.25)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+2.8,3.3,3.6,mat='roof')
    for u in (CU-W2+0.8,CU-4,CU+4,CU+W2-0.8): s.column(u,CV+D2+2.5,0.7,3.3,0.15)
    for u in (CU-6,CU+6): s.dormer(u,CV+D2-2.4,'S',7.3,w=2.0,h=1.8,depth=1.8)
    s.chimney(CU,CV,8.8,11.4,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 3.82m below eave; form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""McCormick House (09000869), 1919 Pinon St., Trinidad, Colorado.
Evidence: Section 7 read, Photos PDF placeholder (text-only): 1891 Queen Anne massive facade large bay left round tower right recessed entrance two-story Colonial porch center square pillars sunburst balustrade, second balcony fishscale, hipped dormer three windows, lower cross gables.
MATCH: assumptive nearest score23 dist17m 214m2 tied margin0 with 82m2 outbuilding; size convergence house chosen flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -72.6deg, W=15.6m D=14.5m centred CU=1.02 CV=1.51 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="09000869"; NAME='McCormick House'; GERS="d2687ec2-4990-4b66-b728-509f9b67d528"
ANG=-72.6; EAVE=6.6; TOTAL=9.8; W=15.6; D=14.5; CU=1.02; CV=1.51
WALL=[0.7, 0.58, 0.46, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-104.52051591666667,37.18222996666667)
FOOTPRINTS=[
 {'gersId': 'd2687ec2-4990-4b66-b728-509f9b67d528', 'version': 4, 'outline': [[-104.5205554, 37.1822394], [-104.5205847, 37.1822321], [-104.5205481, 37.1821386], [-104.5203917, 37.1821775], [-104.5204442, 37.1823119], [-104.5205714, 37.1822803], [-104.5205554, 37.1822394]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000066B098C750215AC07685E39E5397424012537D4251215AC005E4A66153974240AD5FFAA850215AC06C2B5151509742400827FD184E215AC09548A29751974240259930F54E215AC0F81510FF55974240E88EB40A51215AC0409AFBF55497424066B098C750215AC07685E39E53974240",-104.52051591666667,37.18222996666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,3.4,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.75), (4.3, 6.05)]):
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
    s.cyl(CU+W2-2.2,CV+D2-2.2,2.2,0,7.6); s.cone(CU+W2-2.2,CV+D2-2.2,2.6,7.6,10.6)
    s.box(CU-2.6,CU+2.6,CV+D2,CV+D2+2.2,3.2,3.45,mat='roof'); s.box(CU-2.6,CU+2.6,CV+D2,CV+D2+2.2,6.3,6.55,mat='roof')
    for u in (CU-2.3,CU+2.3): s.column(u,CV+D2+1.9,0.6,6.3,0.15)
    s.dormer(CU,CV+D2-2.4,'S',7.1,w=2.6,h=1.5,depth=1.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 4.3m below eave; form-based.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

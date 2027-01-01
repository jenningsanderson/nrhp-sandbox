#!/usr/bin/env python3
"""Bloom, Frank G., House (70000166), 300 block of Main St., Trinidad, Colorado.
Evidence: Nomination + Photo 1 viewed: 1882 French/rococo Victorian brick+native stone three-story 15 rooms, metal-clad Mansard roof central tower/cupola dormers, wood porch/veranda three sides, ornate trim.
MATCH: score51 dist3m name Bloom Mansion margin22; 249m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -63.9deg, W=17.2m D=16.5m centred CU=0.55 CV=1.24 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="70000166"; NAME='Bloom, Frank G., House'; GERS="daef43a9-bf26-4fdd-a182-cedb8e995d60"
ANG=-63.9; EAVE=9.4; TOTAL=12.6; W=17.2; D=16.5; CU=0.55; CV=1.24
WALL=[0.62, 0.42, 0.34, 1]; ROOF=[0.34, 0.36, 0.4, 1]; ACCENT=[0.86, 0.8, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-104.50237545,37.16945948571429)
FOOTPRINTS=[
 {'gersId': 'daef43a9-bf26-4fdd-a182-cedb8e995d60', 'version': 2, 'outline': [[-104.5024387, 37.1694966], [-104.5024662, 37.1694859], [-104.5024501, 37.1694596], [-104.5024608, 37.1694554], [-104.5024084, 37.16937], [-104.5023536, 37.1693913], [-104.5023462, 37.1693793], [-104.5022903, 37.169401], [-104.5022995, 37.1694161], [-104.5022433, 37.1694379], [-104.5023138, 37.1695532], [-104.502366, 37.1695329], [-104.5023713, 37.1695417], [-104.5024481, 37.1695119], [-104.5024387, 37.1694966]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000F000000AA2FA6F427205AC040E48810B29542401B16FE6728205AC00AD1C6B6B1954240CED7762428205AC023FF27DAB095424068E1575128205AC0B790ECB6B095424015CF8F7527205AC0367689EAAD954240C9C1B68F26205AC00CDD369DAE9542404611AD7026205AC0480F8D38AE95424046E6368625205AC0717495EEAE9542400553CDAC25205AC03B75406DAF954240A60815C124205AC0F9991F24B095424016D5C7E825205AC0517754EBB3954240D427B9C326205AC04B8C0A41B3954240BCFCF3D926205AC07567DC8AB3954240FD5B131C28205AC03464E190B2954240AA2FA6F427205AC040E48810B2954240",-104.50237545,37.16945948571429)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,4.0,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=4
    for i,(h0,h1) in enumerate([(0.9, 2.58), (4.13, 5.72), (7.27, 8.85)]):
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
    s.box(CU-1.6,CU+1.6,CV+D2-2.4,CV+D2+0.6,9.0,12.2,mat='wall'); s.pyramid(CU,CV+D2-0.9,1.9,1.8,12.2,14.2)
    for u in (CU-5,CU+5): s.dormer(u,CV+D2-2.2,'S',9.8,w=1.5,h=1.5,depth=1.6)
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+2.4,3.3,3.55,mat='roof')
    for u in (CU-W2+0.6,CU,CU+W2-0.6): s.column(u,CV+D2+2.1,0.6,3.3,0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 4.77m far below 3-story; form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

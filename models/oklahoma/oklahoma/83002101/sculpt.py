#!/usr/bin/env python3
"""Luster, Melvin F., House (83002101), 300 3rd St., NE, Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Two-story red-brick house 1926, running bond/soldier courses, 6/1 sash single/paired/triple, covered arched porch on unfluted columns with limestone keystones, dentils/limestone sills, tile hip roof in photo, side porte-cochere.
MATCH: chosen GERS 91bf3c62-4a7e-40fd-b505-e87a17d1b85d v2 score 90.0 dist 0.0 m area 333.5 m2 name=None. 
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 23.7 x 19.6 m within footprint extents, centre offset (-2.1,-1.4) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002101"; NAME="Luster, Melvin F., House"; GERS="91bf3c62-4a7e-40fd-b505-e87a17d1b85d"
ANG=-180; EAVE=8; TOTAL=10.6; W=23.73; D=19.63; UC=-2.07; VC=-1.40
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.55, 0.25, 0.16, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.50717112,35.47042349)
FOOTPRINTS=[
 {'gersId': '91bf3c62-4a7e-40fd-b505-e87a17d1b85d', 'version': 2, 'outline': [[-97.5070213, 35.4703796], [-97.5070174, 35.4705235], [-97.5071037, 35.470525], [-97.5071062, 35.4704289], [-97.5071332, 35.4704294], [-97.5071313, 35.4704998], [-97.507254, 35.470502], [-97.5072547, 35.4704744], [-97.5072677, 35.4704746], [-97.5072691, 35.4704223], [-97.5072559, 35.470422], [-97.5072568, 35.4703852], [-97.5072782, 35.4703855], [-97.5072792, 35.4703495], [-97.5071626, 35.4703474], [-97.5071621, 35.4703682], [-97.5071384, 35.4703678], [-97.5071381, 35.4703817], [-97.5070213, 35.4703796]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001300000007787709736058c0505a136635bc414030e01bf9726058c0ee3f321d3abc41408fcb1363746058c0a779c7293abc41405326906d746058c0f04ba20337bc4140d02dcfde746058c0d809d40737bc4140ca11d7d6746058c024e3625639bc4140f9307bd9766058c0ef59d76839bc414082cf6adc766058c078cd508138bc41404c74f112776058c0a24cfe8238bc41405eb1d018776058c091e744cc36bc4140ff4c73e1766058c0d2a8c0c936bc41401cab39e5766058c0df420d9535bc414052befb3e776058c09d81919735bc41403a7c2d43776058c05018946934bc414047301f5a756058c01b61f65734bc414053510658756058c0090a720635bc4140eea29ef4746058c0b50b170335bc41408f835cf3746058c08511b17735bc414007787709736058c0505a136635bc4140",-97.50717112,35.47042349)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 23.7 x 19.6 m, eave 8 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,6.7,over=0.4)
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(5):
        t=(i+0.5)/5
        if abs(t-0.5)>0.01 or 2>2: s.win(F,t,1.5,0.35,3.40,'rect')
        for fl in range(1,2): s.win(F,t,1.23,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(4):
        t=(i+0.5)/4
        for fl in range(2): s.win(Lf,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'rect'); s.win(Rt,t,1.20,fl*4.00+0.55,fl*4.00+3.55,'rect')
    for i in range(2): s.win(Bk,(i+0.5)/2,1.20,4.00+0.55,4.00+3.55,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.box(U0+W*0.36,U1-W*0.36,V1,V1+2.0,2.9,3.25,mat='roof')
    for uu in (U0+W*0.38,U0+W*0.5,U1-W*0.38): s.column(uu,V1+1.75,0,2.9,0.16,mat='trim')
    s.steps(F,0.5,w=3.0,top=0.45,n=3)
    s.chimney(U1-W*0.18,VC,EAVE-1,TOTAL+0.9,0.95)
    s.dormer(UC,V1-D*0.22,'N',EAVE-1.1,w=1.5,h=1.5,depth=1.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8 m/total 10.6 m from 2 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

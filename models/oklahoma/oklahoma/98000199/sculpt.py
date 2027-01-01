#!/usr/bin/env python3
"""Milk Bottle Grocery (98000199), 2426 N. Classen Blvd., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). One-story triangular Milk Bottle Grocery, smallest OKC triangle building, oversized milk-bottle advertising device on roof added c.1948; photo small brick store with white band/parapet, awning, tall white bottle with cap/label centred on roof.
MATCH: chosen GERS 72df0a9e-78e9-4d65-9e5f-5d32859028b2 v1 score 48.0 dist 11.3 m area 41.3 m2 name='Milk Grocery'. 
Frame: u at -90 deg, front facade at +v (0 deg math), modelled 10.0 x 8.0 m within footprint extents, centre offset (-0.9,-1.9) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="98000199"; NAME="Milk Bottle Grocery"; GERS="72df0a9e-78e9-4d65-9e5f-5d32859028b2"
ANG=-90; EAVE=4.5; TOTAL=11; W=10.00; D=8.00; UC=-0.85; VC=-1.87
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.53214698,35.49418665)
FOOTPRINTS=[
 {'gersId': '72df0a9e-78e9-4d65-9e5f-5d32859028b2', 'version': 1, 'outline': [[-97.5321235, 35.4941516], [-97.5321254, 35.4942396], [-97.5322118, 35.4942388], [-97.532163, 35.4941892], [-97.5321347, 35.4941491], [-97.5321235, 35.4941516]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000b77bb94f0e6258c00fa2105c40bf4140bd97b1570e6258c0ae31433e43bf4140e6e214c20f6258c007358d3743bf41400a4966f50e6258c0a9047a9741bf41404664b37e0e6258c086ec174740bf4140b77bb94f0e6258c00fa2105c40bf4140",-97.53214698,35.49418665)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 10.0 x 8.0 m, eave 4.5 m
    s.prism(UVPTS,0,EAVE,mat='wall',cap='roof')
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(1):
        t=(i+0.5)/1
        if abs(t-0.5)>0.01 or 1>2: s.win(F,t,1.5,0.35,3.40,'rect')
    for i in range(1):
        t=(i+0.5)/1
        for fl in range(1): s.win(Lf,t,1.20,fl*4.50+0.55,fl*4.50+4.05,'rect'); s.win(Rt,t,1.20,fl*4.50+0.55,fl*4.50+4.05,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    for i in range(1): s.box(U0+W*i/1+0.3,U0+W*(i+1)/1-0.3,V1,V1+1.0,3.1,3.32,mat='accent')
    s.cyl(UC,VC,1.55,EAVE,TOTAL-2.2,mat='trim',seg=18); s.cone(UC,VC,1.55,TOTAL-2.2,TOTAL-0.7,mat='trim',seg=18); s.cyl(UC,VC,0.52,TOTAL-0.9,TOTAL,mat='trim',seg=12)
    s.box(UC-1.0,UC+1.0,VC+1.35,VC+1.62,EAVE+1.2,EAVE+3.2,mat='accent')  # bottle label
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.5 m/total 11 m from 1 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

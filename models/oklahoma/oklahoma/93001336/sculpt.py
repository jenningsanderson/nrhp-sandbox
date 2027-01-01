#!/usr/bin/env python3
"""American Legion Hut (93001336), Jct. of Fifth and Little Sts., SW corner, Edmond.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). One-story rectangular sandstone Craftsman Legion Hut, 60 ft N-S x 30 ft E-W, main entrance south, front-gabled roof with rear shed extension, open eaves, central gabled porch with round emblem, paired windows flanking entry in photo.
MATCH: chosen GERS cc876719-3553-4a5d-b8f5-a2b60d43deec v3 score 90.0 dist 0.0 m area 273.8 m2 name='Christ Reformed Baptist Church'. Footprint larger than 60x30 ft plan; modelled documented plan centred in footprint.
Frame: u at -180 deg, front facade at +v (-90 deg math), modelled 8.9 x 17.9 m within footprint extents, centre offset (-0.3,-0.6) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="93001336"; NAME="American Legion Hut"; GERS="cc876719-3553-4a5d-b8f5-a2b60d43deec"
ANG=-180; EAVE=4.5; TOTAL=7; W=8.95; D=17.87; UC=-0.31; VC=-0.62
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="stone"
ANCHOR=(-97.48008654,35.65018290)
FOOTPRINTS=[
 {'gersId': 'cc876719-3553-4a5d-b8f5-a2b60d43deec', 'version': 3, 'outline': [[-97.4801336, 35.6502665], [-97.4801538, 35.6500862], [-97.4801166, 35.6500827], [-97.4801169, 35.6500692], [-97.4800748, 35.6500661], [-97.4800708, 35.6500781], [-97.4800344, 35.6500757], [-97.4800125, 35.6502528], [-97.4800177, 35.6502548], [-97.4800149, 35.6503015], [-97.4801201, 35.650311], [-97.4801253, 35.6502666], [-97.4801336, 35.6502665]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000007d6d4782ba5e58c09a97c3ee3bd34140350301d7ba5e58c05b4a4c0636d3414012d1f93aba5e58c00219f0e835d3414071f03b3cba5e58c08511b17735d341408f68a78bb95e58c07fdeaf5d35d34140ee70e07ab95e58c044ac59c235d341401e3d34e2b85e58c050b637ae35d34140f54a5986b85e58c0f310d77b3bd3414013c0289cb85e58c094089e8c3bd34140ef456a90b85e58c016855d143dd34140bee9a749ba5e58c0529d0e643dd34140dc5e775fba5e58c02f579aef3bd341407d6d4782ba5e58c09a97c3ee3bd34140",-97.48008654,35.65018290)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 8.9 x 17.9 m, eave 4.5 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.4)
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(3):
        t=(i+0.5)/3
        if abs(t-0.5)>0.01 or 1>2: s.win(F,t,1.0,0.35,3.40,'rect')
    for i in range(5):
        t=(i+0.5)/5
        for fl in range(1): s.win(Lf,t,0.80,fl*4.50+0.55,fl*4.50+4.05,'rect'); s.win(Rt,t,0.80,fl*4.50+0.55,fl*4.50+4.05,'rect')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.box(U0+W*0.36,U1-W*0.36,V1,V1+2.0,2.9,3.25,mat='roof')
    for uu in (U0+W*0.38,U0+W*0.5,U1-W*0.38): s.column(uu,V1+1.75,0,2.9,0.16,mat='trim')
    s.steps(F,0.5,w=3.0,top=0.45,n=3)
    s.win(F,0.5,0.9,4.7,5.6,'disc')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.5 m/total 7 m from 1 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Oklahoma Presbyterian College (76001556), 601 N. 16th St., Durant.
Evidence read/viewed: Oklahoma Presbyterian College main building 1909-10, three-story (basement+2, partial 4th lost to fire) red brick white stone trim, solid 50x160 ft rectangle, massive square false-fronted central section flanked symmetrical wings, faces east, broad rock-faced stair to balconied terrace, dressed stone main doorway/window cornices/corner towers/pilasters; second 1918 building south + walkway not modelled; photos show long 3-story brick block, central projection, regular windows.
MATCH: point-in-footprint score 90.0 area 1038.7 m2 57.7x18.0 m vs nomination 48.8x15.2 m, name Choctaw Nation complex; main building only, second building flagged not modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 57.7m at 89.9deg, v depth 18.0m, centre offset (0.0,-0.0) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76001556"; NAME="Oklahoma Presbyterian College"; GERS="b0b522df-d1e2-480b-b2aa-18f9f7f2bae1"
ANG=89.9; EAVE=11.2; TOTAL=12.4; W=57.7; D=18.0; CU=0.0; CV=-0.0
WALL=[0.42, 0.16, 0.11, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-96.39336725,34.0001159)
FOOTPRINTS=[
 {'gersId': 'b0b522df-d1e2-480b-b2aa-18f9f7f2bae1', 'version': 1, 'outline': [[-96.3932705, 33.9998545], [-96.3932691, 34.0003769], [-96.3934639, 34.0003773], [-96.3934655, 33.9998549], [-96.3932705, 33.9998545]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d2fe07582b1958c01421753bfbff4040c0c128522b1958c04196aa590c00414006aa35832e1958c09494055d0c004140ada6eb892e1958c0681fd03efbff4040d2fe07582b1958c01421753bfbff4040",-96.39336725,34.0001159)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+.35,mat='roof')
    s.box(CU-5.5,CU+5.5,V1-1.0,V1+1.1,0,EAVE+1.0,mat='wall')
    for t in [.08,.18,.28,.72,.82,.92]:
     for h0,h1 in ((1.1,3.1),(4.6,6.9),(8.1,10.3)): s.win(F,t,1.15,h0,h1); s.win(Bk,t,1.15,h0,h1)
    PF=((CU-5.5,V1+1.1),(CU+5.5,V1+1.1))
    s.win(PF,.5,1.9,3.5,6.4,'door')
    for t in (.22,.78):
     for h0,h1 in ((4.6,6.9),(8.1,10.3)): s.win(PF,t,1.2,h0,h1)
    for seg in (Lf,Rt):
     for t in (.35,.65):
      for h0,h1 in ((4.6,6.9),(8.1,10.3)): s.win(seg,t,1.1,h0,h1)
    for u in (U0+.7,U1-.7): s.box(u-.75,u+.75,V1-.4,V1+.75,0,EAVE+.7,mat='wall')
    s.band(U0,U1,V0,V1,10.7,11.2,mat='trim',off=.1)
    s.box(CU-4.6,CU+4.6,V1+1.1,V1+3.6,3.25,3.55,mat='trim')
    s.rail(((CU-4.6,V1+3.5),(CU+4.6,V1+3.5)),3.55,4.4,n=11)
    s.steps(((CU-4.6,V1+3.6),(CU+4.6,V1+3.6)),.5,w=6.5,top=3.25,n=7)
    # stage-5 fix: massive false front, rock stair/terrace, corner towers/pilasters, deeper brick
    s.box(CU-6.4,CU+6.4,V1-.6,V1+1.45,0,EAVE+1.7,mat='wall')
    s.box(CU-6.7,CU+6.7,V1+1.2,V1+1.65,EAVE+1.55,EAVE+1.95,mat='trim')
    for u in (U0+.8,U1-.8):
     s.box(u-1.05,u+1.05,V1-.7,V1+1.05,0,EAVE+1.15,mat='wall'); s.pyramid(u,V1+.18,1.25,.95,EAVE+1.15,EAVE+2.15,mat='roof')
    for u in [U0+4+i*(W-8)/8 for i in range(9)]: s.box(u-.34,u+.34,V1,V1+.22,0,EAVE,mat='wall')
    for uu in (CU-5.0,CU+5.0): s.box(uu-.45,uu+.45,V1+1.1,V1+3.8,0,3.9,mat='accent')
    s.rail(((CU-4.6,V1+3.62),(CU+4.6,V1+3.62)),3.55,4.5,n=15)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.2m/total 12.4m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

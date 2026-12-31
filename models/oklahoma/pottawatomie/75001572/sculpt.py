#!/usr/bin/env python3
"""St. Gregory's Abbey and College (75001572), 1900 W. MacArthur Dr., Shawnee.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok4-4). 1915 Tudor Gothic Benedictine Hall, five-story 90x260 ft, deep-red brick with white terra-cotta embellishments, turreted central tower ~100 ft with empty south niche for St Gregory statue (statue not modelled as spire), crenellated parapets/turrets, regular grouped windows, central projecting tower bay with arched entry. Photo: south facade, twin turrets flanking tower, wings 4-5 stories.
MATCH: score90 point-in named 'Benedictine Hall' area1486.5, 76.6x25.3m vs nomination 79.2x27.4m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 76.6m at 0deg, v depth 25.3m, centre offset (0.45,-2.0) from anchor; front facade as noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75001572"; NAME="St. Gregory's Abbey and College"; GERS="432bdd1f-dd77-4a5d-a5d7-ded0577097bc"
ANG=0; EAVE=19.0; TOTAL=30.5; W=76.6; D=25.3; CU=0.45; CV=-2.0
WALL=[0.4,0.13,0.1,1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-96.95423441,35.36762150)
FOOTPRINTS=[
 {'gersId': '432bdd1f-dd77-4a5d-a5d7-ded0577097bc', 'version': 2, 'outline': [[-96.9546062, 35.3675748], [-96.9546067, 35.3675175], [-96.9545848, 35.3675174], [-96.9543319, 35.367516], [-96.9543321, 35.3674895], [-96.9542124, 35.3674889], [-96.9541602, 35.3674886], [-96.9541599, 35.3675194], [-96.9538543, 35.3675177], [-96.953854, 35.367546], [-96.9538312, 35.3675459], [-96.9538092, 35.3675457], [-96.9538087, 35.3676003], [-96.953808, 35.367678], [-96.9538552, 35.3676783], [-96.9538549, 35.3677176], [-96.9540246, 35.3677186], [-96.954025, 35.3676748], [-96.9540696, 35.367675], [-96.9541636, 35.3676756], [-96.9541678, 35.3676848], [-96.9541896, 35.3676848], [-96.9541926, 35.3676764], [-96.9543129, 35.3676775], [-96.9543177, 35.3676844], [-96.954342, 35.3676845], [-96.9543454, 35.3676783], [-96.9543509, 35.3676783], [-96.9544398, 35.3676788], [-96.9544395, 35.3677136], [-96.9546005, 35.3677145], [-96.9546009, 35.3676688], [-96.9546503, 35.3676691], [-96.9546509, 35.367598], [-96.9546511, 35.367575], [-96.9546062, 35.3675748]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000024000000c4639a44183d58c0b86ae8b00caf4140b842b346183d58c0959a3dd00aaf41408f50d8ea173d58c000db66cf0aaf4140e4011bc6133d58c0dd60a8c30aaf414079c1f1c6133d58c0cb0f5ce509af414003dce2d0113d58c04e9253e009af41404589f1f5103d58c09053cfdd09af4140e569aff4103d58c0a1d22de00aaf414089e9e7f20b3d58c0bf19ebd10aaf41402acaa5f10b3d58c047e350bf0baf4140e27904920b3d58c0b3237abe0baf4140ee27be350b3d58c089a4ccbc0baf4140fa48a5330b3d58c0f93fd1860daf414071aab5300b3d58c0b6ba9c1210af4140a747aef60b3d58c075f9201510af414047286cf50b3d58c0f114cd5e11af4140162532bd0e3d58c0c290306711af414040a4dfbe0e3d58c01cc8c4f70faf4140e686f0790f3d58c0454772f90faf414027423404113d58c0c2c47afe0faf41405cf9d115113d58c03f9ea74b10af4140bc8b4171113d58c03f9ea74b10af414074c5d67d113d58c069c1300510af4140a9e96976133d58c0cefc6a0e10af41409ddf8b8a133d58c0ec9f4c4810af4140c0cc77f0133d58c0815f234910af4140a285bafe133d58c075f9201510af41401f1acc15143d58c075f9201510af41400dc0ab8a153d58c05db7521910af4140aea06989153d58c0b0253f3d11af4140b20fb22c183d58c0ebe1cb4411af4140dc8e5f2e183d58c039e16fc50faf4140766792fd183d58c0f81ff4c70faf414035a61600193d58c09a0986730daf4140ca65ed00193d58c0e2e995b20caf4140c4639a44183d58c0b86ae8b00caf4140",-96.95423441,35.36762150)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,CV-9,CV+9,0,EAVE)
    s.box(U0,U1,CV-9,CV+9,EAVE,EAVE+0.6,mat='roof')
    s.box(CU-7,CU+7,V0,CV+9,0,25.5,mat='wall'); s.box(CU-7.6,CU+7.6,V0-0.4,CV+9.4,25.5,26.3,mat='trim')
    s.cyl(CU-8.2,V0+1.2,1.9,0,28.0,mat='wall',seg=12); s.cyl(CU+8.2,V0+1.2,1.9,0,28.0,mat='wall',seg=12)
    s.cone(CU-8.2,V0+1.2,2.1,28.0,TOTAL,mat='trim',seg=12); s.cone(CU+8.2,V0+1.2,2.1,28.0,TOTAL,mat='trim',seg=12)
    # Stage 2
    for fl in range(5):
     h=2.2+fl*3.5
     for i in range(18):
      if 7<=i<=10: continue
      s.win(((U0,CV-9),(U1,CV-9)),(i+0.5)/18,1.5,h,h+2.1,'gothic')
     for i in range(14): s.win(((U1,CV+9),(U0,CV+9)),(i+0.5)/14,1.4,h,h+2.1,'gothic')
    for fl in range(6):
     h=2.2+fl*3.7
     for t in (0.28,0.5,0.72): s.win(((CU-7,V0),(CU+7,V0)),t,1.5,h,h+2.4,'gothic')
    s.win(((CU-7,V0),(CU+7,V0)),0.5,2.6,0.1,4.2,'gothic')
    # Stage 3
    for h in (5.6,9.1,12.6,16.1,18.6): s.band(U0,U1,CV-9,CV+9,h,h+0.35,mat='trim',off=0.08)
    s.box(CU-0.9,CU+0.9,V0-0.25,V0,20.5,24.5,mat='accent')
    for i in range(16): s.box(U0+2+i*4.6,U0+3.4+i*4.6,CV-9.3,CV-8.8,EAVE+0.6,EAVE+1.5,mat='wall')
    s.steps(((CU-7,V0),(CU+7,V0)),0.5,w=4.0,top=0.8,n=4)
# Stage 5 fix: turreted tower thin/short, twin turrets/crenellation/terra-cotta weak, brick pale
    s.box(CU-8.2,CU+8.2,V0-0.5,CV+9.5,0,26.2,mat='wall')
    s.box(CU-8.9,CU+8.9,V0-0.9,CV+9.9,26.2,27.1,mat='trim')
    for uu in (CU-9.4,CU+9.4):
        s.cyl(uu,V0+0.6,2.55,0,28.4,mat='wall',seg=14); s.cone(uu,V0+0.6,2.85,28.4,TOTAL,mat='trim',seg=14)
        for h in (7.0,14.0,21.0): s.cyl(uu,V0+0.6,2.7,h,h+0.5,mat='trim',seg=14)
    for i in range(18): s.box(U0+1.2+i*4.25,U0+2.9+i*4.25,CV-9.55,CV-8.75,EAVE+0.5,EAVE+1.9,mat='wall')
    for i in range(7): s.box(CU-8.4+i*2.8,CU-6.9+i*2.8,V0-0.95,V0-0.25,27.1,28.2,mat='wall')
    for h in (5.5,9.0,12.5,16.0,18.45): s.band(U0,U1,CV-9,CV+9,h,h+0.55,mat='trim',off=0.18)
    s.win(((CU-7,V0-0.52),(CU+7,V0-0.52)),0.5,2.2,20.3,24.9,'gothic')
    for fl in range(6):
        h=2.2+fl*3.7
        for t in (0.28,0.5,0.72): s.win(((CU-8.2,V0-0.52),(CU+8.2,V0-0.52)),t,1.85,h,h+2.65,'gothic')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 19.0m/total 30.5m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

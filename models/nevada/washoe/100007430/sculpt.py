#!/usr/bin/env python3
"""St. Thomas Aquinas Cathedral Complex (100007430), 310 West 2nd St., Reno.
Evidence read/viewed: Substitute SHPO summary (NPS PDF not digitized): Renaissance/Classical/Neo-Baroque brick cathedral, cruciform N-S nave E-W transept, front-gabled roof, small domed cupola crossing, pedimented north facade between identical square domed-cupola bell towers, three processional doors, rusticated stone+brick rounded stained glass molded cornices columns. School+rectory Spanish Colonial contributing, flagged not modelled. Text-only substitute.
MATCH: Top c9946e97 score136 point-in+overlap+name Saint Thomas Aquinas Cathedral area851m2; cathedral only modelled.
Frame: u at 14deg from east, u -14..14m, v -17..17m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.817392425, 39.525850675), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Held pending independent judge (sculptor a558ba99-df9a-4c6c-af6d-d579749e8a49); same-agent self-check only.
"""
import math, sys
from pathlib import Path
REF="100007430"; NAME='St. Thomas Aquinas Cathedral Complex'; GERS="c9946e97-be29-4189-a7a8-9bd571f93500"
ANG=14; EAVE=11; TOTAL=16.5
U0,U1,V0,V1=-14,14,-17,17
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.42, 0.34, 0.28, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-119.817392425,39.525850675)
FOOTPRINTS=[
 {'gersId': 'c9946e97-be29-4189-a7a8-9bd571f93500', 'version': 2, 'outline': [[-119.8175322, 39.5259275], [-119.8175215, 39.5259295], [-119.8174865, 39.525819], [-119.8175459, 39.5258078], [-119.8175298, 39.5257572], [-119.817548, 39.5257538], [-119.8175257, 39.5256833], [-119.8174762, 39.5256926], [-119.8174678, 39.5256661], [-119.8172679, 39.5257037], [-119.8172573, 39.5257172], [-119.8172104, 39.525726], [-119.8172247, 39.5257713], [-119.8172117, 39.5257737], [-119.8172347, 39.5258462], [-119.8172477, 39.5258438], [-119.8172888, 39.5259734], [-119.8172807, 39.5259749], [-119.8172996, 39.5260349], [-119.8173856, 39.5260187], [-119.8173832, 39.5260109], [-119.8174693, 39.5259947], [-119.8174718, 39.5260025], [-119.8175512, 39.5259875], [-119.8175322, 39.5259275]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000539b937252f45dc09548a29751c34340b891b24552f45dc0354069a851c34340fa9ae5b251f45dc0c64e78094ec34340a6de09ac52f45dc0a97d84ab4dc3434059a0826852f45dc07ad10d034cc3434041bad8b452f45dc0b55f88e64bc34340ee48505752f45dc0d4c6229749c343408910b28751f45dc0e65f26e549c343401ea2766451f45dc0d50eda0649c3434085a4051e4ef45dc06f7143424ac34340b4fa8ff14df45dc0ec7882b34ac34340de7cd92c4df45dc0155454fd4ac34340f0fed3684df45dc0745655794cc34340265a4d324df45dc0684c778d4cc34340026ac5924df45dc0e9dca3ed4ec34340cc0e4cc94df45dc0f5e681d94ec34340c6d8ae754ef45dc070c8ab1853c34340ba89b5534ef45dc02902412553c343402b42fba24ef45dc0fe06921c55c343402a0eb10b50f45dc0cfcaac9454c343403013a00150f45dc0766b3e5354c34340fa3ec16a51f45dc0462f59cb53c34340bf993d7551f45dc09f8ec70c54c343408eb344c252f45dc06a4df38e53c34340539b937252f45dc09548a29751c34340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.5,8.5,V0,V1-4,0,EAVE)
    s.roof_gable(-8.5,8.5,V0,V1-4,EAVE,TOTAL,axis='v',over=.45)
    s.walls(U0,U1,-2,8,0,9.8); s.roof_gable(U0,U1,-2,8,9.8,14.6,axis='u',over=.45)  # transept
    s.cyl(0,3,2.6,14.2,16.4,mat='trim',seg=12); s.cone(0,3,2.9,16.4,19.2,mat='roof',seg=12)  # crossing cupola
    for sx in (-1,1):  # twin towers front (+v)
        cx=sx*10.8
        s.walls(cx-3.4,cx+3.4,V1-7.5,V1,0,17.5)
        s.box(cx-3.8,cx+3.8,V1-7.9,V1+.4,17.5,18.3,mat='trim')
        s.cyl(cx,V1-3.75,2.7,18.3,20.0,mat='trim',seg=12)
        s.cone(cx,V1-3.75,3.1,20.0,23.2,mat='roof',seg=12)
        s.box(cx-.09,cx+.09,V1-3.84,V1-3.66,23.2,24.3,mat='trim')
        for zz in (5.5,10.5,14.2):
            s.win(((cx-3.4,V1),(cx+3.4,V1)),.5,1.6,zz,zz+2.7,'arch')
    s.walls(-7.4,7.4,V1-4,V1,0,12.5,sides='NESW')  # pedimented front block
    s.roof_gable(-7.4,7.4,V1-4,V1,12.5,16.8,axis='v',over=.4)
    for t in (.28,.5,.72): s.win(((-7.4,V1),(7.4,V1)),t,1.9,.6,4.4,'arch')
    s.win(((-7.4,V1),(7.4,V1)),.5,2.4,6.4,10.6,'arch')
    s.box(-8,8,V1,V1+2.2,0,.6,mat='trim'); s.steps(((-7.4,V1+2.2),(7.4,V1+2.2)),.5,w=7,top=.6,n=3)
    for sx in (-1,1):
        seg=((sx*8.5,V0),(sx*8.5,V1-4)) if sx<0 else ((sx*8.5,V1-4),(sx*8.5,V0))
        for t in (.16,.36,.62,.84): s.win(seg,t,1.45,2.6,8.4,'arch')
    s.band(-8.5,8.5,V0,V1,9.9,10.55,mat='trim',off=.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 11m/total 16.5m from nomination form, photo proportion and Overture height None.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"pending independent judge; same-agent self-check only"}))
if __name__=="__main__":
    main()

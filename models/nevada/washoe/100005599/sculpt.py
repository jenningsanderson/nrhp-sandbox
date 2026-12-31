#!/usr/bin/env python3
"""Trinity Episcopal Cathedral (100005599), 200 Island Ave., Reno.
Evidence read/viewed: Substitute SHPO nomination summary (NPS PDF not digitized): Late Gothic Revival poured concrete resembling stone, tall steep front gable, square bell tower, primary gabled mass shed side aisles/chapel, pointed-arch doors/windows stained glass carved wood doors, belt course crypt/main, nave N-S transept E-W, buttressed aisles. Text-only substitute, no photo viewed.
MATCH: Top 5b2b5616 score120 point-in+polygon overlap area722m2 name/overlap accepted; parish house separate candidate not modelled.
Frame: u at 15deg from east, u -11..11m, v -19..19m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.81467028947368, 39.52372999473685), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Held pending independent judge (sculptor a558ba99-df9a-4c6c-af6d-d579749e8a49); same-agent self-check only.
"""
import math, sys
from pathlib import Path
REF="100005599"; NAME='Trinity Episcopal Cathedral'; GERS="5b2b5616-99dd-4849-8d92-89146a838c94"
ANG=15; EAVE=9.5; TOTAL=15.5
U0,U1,V0,V1=-11,11,-19,19
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.45, 0.38, 0.3, 1]; TEXTURE="ashlar"
ANCHOR=(-119.81467028947368,39.52372999473685)
FOOTPRINTS=[
 {'gersId': '5b2b5616-99dd-4849-8d92-89146a838c94', 'version': 3, 'outline': [[-119.8147716, 39.5236013], [-119.814728, 39.5234737], [-119.8144708, 39.523526], [-119.8145264, 39.5236885], [-119.8145544, 39.5236828], [-119.8145688, 39.5237249], [-119.814577, 39.5237233], [-119.8146114, 39.5238238], [-119.8146337, 39.5238192], [-119.8146406, 39.5238396], [-119.8146722, 39.5238332], [-119.8146815, 39.5238602], [-119.814759, 39.5238444], [-119.8147498, 39.5238174], [-119.8147681, 39.5238136], [-119.8147612, 39.5237933], [-119.8147891, 39.5237876], [-119.8147284, 39.5236101], [-119.8147435, 39.523607], [-119.8147716, 39.5236013]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000140000006aedc73725f45dc051d20d5e05c34340acc8e88024f45dc076e8aa2f01c343400163224a20f45dc0874d64e602c34340a26e563321f45dc049658a3908c343400734c7a821f45dc026bdb90908c34340e3152de521f45dc0e9cce26a09c34340b9c4910722f45dc09cd3765d09c34340b97cda9722f45dc0e8ee84a80cc343400cee62f522f45dc02982ee810cc343409bbf531223f45dc0c42c0f2d0dc3434077fddd9623f45dc08e475ff70cc3434000cadfbd23f45dc08856ddd90dc34340c9c7ee0225f45dc0ac1853550dc343400b5b58dc24f45dc0b209d5720cc34340bdd4192925f45dc09a99f4520cc343402f03290c25f45dc095aeaaa80bc34340c9682e8125f45dc07106da780bc34340d647968224f45dc07aaddfa705c343403bc8ebc124f45dc0747ade8d05c343406aedc73725f45dc051d20d5e05c34340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7,7,V0,V1-6,0,EAVE)  # nave
    s.roof_gable(-7,7,V0,V1-6,EAVE,TOTAL,axis='v',over=.4)
    s.walls(U0,U1,2,12,0,8.2)  # transept
    s.roof_gable(U0,U1,2,12,8.2,13.2,axis='u',over=.4)
    for sx in (-1,1):
        s.walls(sx*7 if sx>0 else -10.5, sx*10.5 if sx>0 else -7, V0+2,2,0,5.6)
        s.roof_shed_u(sx*7 if sx>0 else -10.5, sx*10.5 if sx>0 else -7, V0+2,2, 6.4 if sx<0 else 5.6, 5.6 if sx<0 else 6.4,over=.25)
        for v in (-15,-10,-5,0): s.box(sx*10.5-.35,sx*10.5+.35,v-.4,v+.4,0,5.6,mat='accent')  # buttresses
    s.walls(6.5,11.5,V1-11,V1-1,0,19)  # square bell tower front corner
    s.pyramid(9,V1-6,2.9,2.9,19,22.5)
    for zz in (11,15.5):
        s.win(((6.5,V1-1),(11.5,V1-1)),.5,1.5,zz,zz+2.6,'gothic')
        s.win(((11.5,V1-11),(11.5,V1-1)),.5,1.5,zz,zz+2.6,'gothic')
    s.walls(-7,7,V1-6,V1,0,EAVE,sides='NESW')
    s.roof_gable(-7,7,V1-6,V1,EAVE,TOTAL,axis='v',over=.4)
    s.win(((-7,V1),(7,V1)),.5,2.6,.2,4.6,'gothic')
    s.win(((-7,V1),(7,V1)),.5,3.4,6.2,11.5,'gothic')
    for seg in (Lf,Rt):
        for t in (.18,.38,.58,.82): s.win(seg,t,1.35,2.2,7.6,'gothic')
    s.band(-7,7,V0,V1,3.1,3.45,mat='trim',off=.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 9.5m/total 15.5m from nomination form, photo proportion and Overture height 8.399788856506348.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"pending independent judge; same-agent self-check only"}))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Newlands, Senator Francis G., House (66000459), 17 Elm Ct., Reno.
Evidence read/viewed: 1890 Shingle Style 2.5-story large rectangular gable roof, single-story library wing southeast, redwood shingles/cedar shake later asbestos shingle. Photo1 gabled shingle house among trees, chimney. NHL.
MATCH: Top 77ab5350 score120 point-in+overlap area493m2 name Francis G. Newlands Home; footprint includes wings/merged, main+library wing modelled inside.
Frame: u at 20deg from east, u -13..13m, v -9..9m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.82061089545455, 39.52147023181818), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix applied, held pending independent re-judge (sculptor a558ba99-df9a-4c6c-af6d-d579749e8a49); same-agent self-check only.
"""
import math, sys
from pathlib import Path
REF="66000459"; NAME='Newlands, Senator Francis G., House'; GERS="77ab5350-903a-4654-9d48-f1ec699ea79e"
ANG=20; EAVE=7.0; TOTAL=10.4
U0,U1,V0,V1=-13,13,-9,9
WALL=[0.48, 0.34, 0.26, 1]; ROOF=[0.36, 0.28, 0.22, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="shingle-wall"
ANCHOR=(-119.82061089545455,39.52147023181818)
FOOTPRINTS=[
 {'gersId': '77ab5350-903a-4654-9d48-f1ec699ea79e', 'version': 3, 'outline': [[-119.8207805, 39.5213082], [-119.8206213, 39.521414], [-119.8206423, 39.5214328], [-119.8205775, 39.5214759], [-119.8205564, 39.5214571], [-119.8205367, 39.5214702], [-119.8204743, 39.5214144], [-119.8204038, 39.5214613], [-119.8204157, 39.5214719], [-119.8204188, 39.5214845], [-119.8204552, 39.5215171], [-119.8204693, 39.521515], [-119.8204938, 39.5215369], [-119.8205378, 39.5215077], [-119.8206389, 39.5215982], [-119.820682, 39.5215695], [-119.8207092, 39.5215939], [-119.8207925, 39.5215386], [-119.8207156, 39.5214698], [-119.8208483, 39.5213816], [-119.8208308, 39.521366], [-119.820839, 39.5213605], [-119.8207805, 39.5213082]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000732cefaa87f45dc07d11233abac24340aa79330f85f45dc099d6a6b1bdc24340b60d486785f45dc0e6875b4fbec2434057957d5784f45dc07a13e8b8bfc2434081a1fdfe83f45dc02d62331bbfc24340bdea5cac83f45dc0576b1789bfc24340586da3a682f45dc0ecd401b5bdc24340e7a0f07e81f45dc098d06e3ebfc24340ff27dab081f45dc039245a97bfc2434082c1dabd81f45dc07a6f0c01c0c2434052f5865682f45dc002678412c1c24340cfb7aa9182f45dc0cdafe600c1c2434087646df882f45dc020949cb8c1c243406f08fab083f45dc05c0eaac3c0c24340d454055985f45dc08453d5bac3c243409e9acb0d86f45dc0a88b14cac2c24340af61e17f86f45dc08425c396c3c24340551344dd87f45dc0024ddfc6c1c243404a54b99a86f45dc0036dbc85bfc243408ade4ec788f45dc03a5edca1bcc243402b63e87d88f45dc0889fff1ebcc2434002124da088f45dc08e76dcf0bbc24340732cefaa87f45dc07d11233abac24340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Steep Shingle gable main 18x12 + front cross gable, separate SE 1-story library wing, short porch, redwood-shingle palette/dark glass.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    # main 18x12 steep Shingle gable (was 26x18 barn block filling merged fp)
    s.walls(-11,7,-6,6,0,7.0); s.roof_gable(-11,7,-6,6,7.0,10.4,axis='u',over=.55)
    s.walls(-7,-1,2,6.6,0,6.8); s.roof_gable(-7,-1,2,6.6,6.8,9.9,axis='v',over=.45)  # front cross gable
    s.walls(7,13,-1,6,0,3.7); s.roof_gable(7,13,-1,6,3.7,6.1,axis='v',over=.45)  # SE 1-story library wing, separate
    W((7,6),(13,6),[.3,.7],1.1,1.2,3.1); W((13,-1),(13,6),[.5],1.1,1.2,3.1)
    s.box(-1,5,6,7.9,0,.7,mat='trim'); s.roof_shed_v(-1,5,5.8,8.1,3.9,3.5,over=.2)  # short porch, not full-width
    for u in (-.6,2,4.6): s.column(u,7.6,.7,3.5,.12)
    for t in (.12,.32,.68,.88):
        W((-11,6),(7,6),[t],1.1,1.3,3.4); W((-11,6),(7,6),[t],1.1,4.4,6.5)
        W((7,-6),(-11,-6),[t],1.05,1.3,3.4); W((7,-6),(-11,-6),[t],1.05,4.4,6.5)
    W((-7,6.6),(-1,6.6),[.5],1.2,4.2,6.4,'gothic'); W((-1,6),(7,6),[.25],1.25,.7,3.3,'door')
    for seg in (((-11,-6),(-11,6)),((7,6),(7,-6))):
        W(seg[0],seg[1],[.35],1.05,1.3,3.4); W(seg[0],seg[1],[.65],1.05,4.4,6.5); W(seg[0],seg[1],[.5],.8,7.7,9.1)
    s.dormer(3,4.2,'N',7.2,w=1.3,h=1.5); s.chimney(-9,0,8,11.2,.85,mat='accent'); s.chimney(5,1,8,11.2,.85,mat='accent')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 7.0m/total 10.4m from nomination form, photo proportion and Overture height 6.079853057861328.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[2.5, 3, 2.5, 3, 3],"stage":5}))
if __name__=="__main__":
    main()

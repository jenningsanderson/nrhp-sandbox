#!/usr/bin/env python3
"""Simpson County Courthouse (85001898), Courthouse Square, Mendenhall.
Evidence: Monumental three-story yellow-brick Neo-Classical courthouse, rectangular central block with porticos breaking forward on each side, quarter-round corner extrusions, central domed octagonal clock tower on square balustraded base with acorn finial, paired shallow saucer domes east/west on clerestory drums, nine-bay north/south elevations with giant-order porticos sheltering three central recessed bays/loggia, pedimented first-story window caps, combined second/attic window frames. Photo 1 (south facade) viewed.
MATCH: Point-in-footprint score 90.0, 1,045.4m2, ~45x29m extents incl. porticos; modelled 40x25m block + porticos/tower inside extents.
Frame: u width 40m at 166deg, v depth 25m, front facade at +v (unless build() notes otherwise).
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Stage-5 fix round addressing independent-judge largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF="85001898"; NAME='Simpson County Courthouse'; GERS="5498b1fa-1ba4-4f06-83b3-e4b436d1eab9"
ANG=166; EAVE=11.0; TOTAL=20.25; W=36; D=22  # block pulled inside footprint extents
WALL=[0.82, 0.68, 0.45, 1]; ROOF=[0.55, 0.56, 0.55, 1]; ACCENT=[0.93, 0.9, 0.84, 1]; TEXTURE="brick"
ANCHOR=(-89.8695724,31.9628283)
FOOTPRINTS=[
 {'gersId': '5498b1fa-1ba4-4f06-83b3-e4b436d1eab9', 'version': 4, 'outline': [[-89.8697525, 31.9627977], [-89.8697657, 31.962736], [-89.86945, 31.9626872], [-89.8694405, 31.9627313], [-89.8693574, 31.9627185], [-89.8693326, 31.9628343], [-89.8693897, 31.9628432], [-89.869372, 31.9629255], [-89.8696992, 31.962976], [-89.8697079, 31.9629355], [-89.8697857, 31.9629475], [-89.8698158, 31.9628075], [-89.8697525, 31.9627977]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000050c76306aa7756c0fd29fae879f63f40af2bc13daa7756c08eaed2dd75f63f4076e09c11a57756c01f4718ab72f63f405854c4e9a47756c0e855f88e75f63f404762388da37756c012c138b874f63f4030963325a37756c091f7054f7cf63f40ac3eb214a47756c00d2d57e47cf63f40b80375caa37756c005fc1a4982f63f40df56d526a97756c039d55a9885f63f40a9e4524ba97756c04ca8e0f082f63f40d201a491aa7756c0d44334ba83f63f40d2a2e30fab7756c0f1d7648d7af63f4050c76306aa7756c0fd29fae879f63f40",-89.8695724,31.9628283)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: low roof fields, high pointed dome with clock faces, quarter-round corners.
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    for cu in (-W2+1.2,W2-1.2):                              # quarter-round corner extrusions
        for cv in (-D2+1.2,D2-1.2):
            s.cyl(cu,cv,2.7,0,EAVE,mat='wall',seg=14)
    s.box(-W2,W2,-D2,D2,EAVE,EAVE+0.35,mat='roof')           # low flat roof field
    s.box(-4.6,4.6,-4.6,4.6,11.3,13.7,mat='wall')            # tower square base
    s.band(-4.6,4.6,-4.6,4.6,13.35,13.7,mat='trim',off=0.09)
    for seg in (((-4.6,4.75),(4.6,4.75)),((4.6,-4.75),(-4.6,-4.75)),
                ((4.75,-4.6),(4.75,4.6)),((-4.75,4.6),(-4.75,-4.6))):
        s.rail(seg,12.55,13.35,n=9)                          # balustraded base
    s.cyl(0,0,3.6,13.7,16.5,mat='wall',seg=8)                # octagonal tower
    for i in range(8):                                       # paired corner columns (single read)
        a=math.radians(22.5+45*i)
        s.column(3.72*math.cos(a),3.72*math.sin(a),13.85,16.35,0.17)
    for seg in (((-1.1,3.62),(1.1,3.62)),((1.1,-3.62),(-1.1,-3.62)),
                ((3.62,-1.1),(3.62,1.1)),((-3.62,1.1),(-3.62,-1.1))):
        s.win(seg,0.5,1.25,14.0,15.35,'arch')
        s.win(seg,0.5,1.45,15.55,16.95,'disc',mat='trim')    # molded clock faces N/S/E/W
    s.cone(0,0,4.05,16.5,19.45,mat='roof',seg=8)             # high pointed dome
    s.cyl(0,0,0.34,19.4,19.85,mat='trim',seg=8)              # acorn finial
    s.cone(0,0,0.42,19.8,20.25,mat='trim',seg=8)
    for seg in (F,Bk):
        for t in (0.07,0.18,0.29,0.4,0.5,0.6,0.71,0.82,0.93):
            s.win(seg,t,1.25,1.2,3.9); s.win(seg,t,1.25,5.0,8.6); s.win(seg,t,1.0,9.2,10.5)
            s.box(-W2+W*t-0.85,-W2+W*t+0.85,(D2 if seg is F else -D2)-0.06,
                  (D2 if seg is F else -D2)+0.06,3.95,4.35,mat='trim')  # pedimented first-story caps
        s.win(seg,0.5,2.0,0.2,4.2,'door')
    for seg in (Lf,Rt):
        for t in (0.14,0.32,0.5,0.68,0.86):
            s.win(seg,t,1.25,1.2,3.9); s.win(seg,t,1.25,5.0,8.6)
        s.win(seg,0.5,1.8,0.2,4.0,'door')
    for sgn in (1,-1):                                       # north/south giant porticos + loggia
        for u in (-6,-2,2,6): s.column(u,sgn*(D2+2.3),0,10.2,0.42)
        s.box(-8,8,min(sgn*D2,sgn*(D2+2.9)),max(sgn*D2,sgn*(D2+2.9)),10.2,11.0,mat='trim')
        s.roof_gable(-8,8,min(sgn*D2,sgn*(D2+2.9)),max(sgn*D2,sgn*(D2+2.9)),11.0,12.55,
                     axis='v',over=0.12,mat='trim',gable='trim')  # triangular pediment breaking roofline
        s.rail(((-7,sgn*(D2+0.45)),(7,sgn*(D2+0.45))),4.55,5.45,n=13)  # recessed loggia balustrade
    for sgn in (1,-1):                                       # east/west porticos in antis
        for v in (-4,0,4): s.column(sgn*(W2+2.0),v,0,10.2,0.38)
        for v in (-5.6,5.6): s.box(sgn*(W2+1.7)-0.45,sgn*(W2+1.7)+0.45,v-0.45,v+0.45,0,10.2,mat='wall')
        s.box(min(sgn*W2,sgn*(W2+2.6)),max(sgn*W2,sgn*(W2+2.6)),-6,6,10.2,11.0,mat='trim')
        s.roof_gable(min(sgn*W2,sgn*(W2+2.6)),max(sgn*W2,sgn*(W2+2.6)),-6,6,11.0,12.35,
                     axis='u',over=0.12,mat='trim',gable='trim')
    for u in (-12,12):                                       # saucer domes on clerestory drums
        s.cyl(u,0,2.9,11.3,13.0,mat='wall',seg=14); s.cone(u,0,3.25,13.0,13.95,mat='roof',seg=14)
    s.band(-W2,W2,-D2,D2,10.45,11.0,mat='trim',off=0.09)
    s.band(-W2,W2,-D2,D2,0.55,1.05,mat='trim',off=0.08)
    s.steps(F,0.5,w=5,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 19.5m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

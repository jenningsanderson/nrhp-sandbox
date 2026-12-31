#!/usr/bin/env python3
"""Catalina Foothills Estates Job 265 House (100000705), 5276 N. Camino Real, Tucson.
Evidence: 1930 Joesler Catalina Foothills Estates Job 265 House: stucco-clad mud-adobe, hierarchical core mass with radiating east/NW wings, low-pitched Mission-tile gabled/hipped roofs at varied heights, buttressed lower level/SE walls, south wrap-around covered porch under hipped tile roof on bracketed wood posts, arched south entry with stepped plastered stair wall, large fixed plate-glass windows, dark wood double-hung windows/French doors, grand fireplace chimney. Section 7 read; Photos PDF not digitized (2.0KB stub), text-only.
MATCH: score 38.0, dist 2.0m, area 404.8m2, bbox 34x25m; modelled core+wings shrunk centred in footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 30m at 12deg, v depth 20m; openings on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100000705"; NAME='Catalina Foothills Estates Job 265 House'; GERS="66d743c4-78cb-4df2-9c60-e83f2bbe7555"
ANG=12; EAVE=5.2; TOTAL=7.4; W=30; D=20
WALL=[0.93, 0.88, 0.78, 1]; ROOF=[0.62, 0.34, 0.22, 1]; ACCENT=[0.16, 0.13, 0.10, 1]; TEXTURE="stucco"
ANCHOR=(-110.93058557,32.30233100)
FOOTPRINTS=[
 {'gersId': '66d743c4-78cb-4df2-9c60-e83f2bbe7555', 'version': 2, 'outline': [[-110.9305256, 32.3023476], [-110.9305936, 32.3023588], [-110.9306085, 32.3023972], [-110.9306421, 32.3023879], [-110.9306648, 32.3024465], [-110.9307465, 32.3024238], [-110.9307215, 32.3023593], [-110.9306906, 32.3023679], [-110.9306742, 32.3023254], [-110.9306823, 32.30229], [-110.9306562, 32.3022857], [-110.930668, 32.3022343], [-110.9305666, 32.3022177], [-110.9305567, 32.3022604], [-110.9303965, 32.302234], [-110.9303815, 32.3022993], [-110.9304503, 32.3023106], [-110.9304397, 32.3023563], [-110.9305205, 32.3023697], [-110.9305256, 32.3023476]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000014000000cf053fbb8dbb5bc015037f53b32640407b7775d88ebb5bc033d472b1b32640404c38f4168fbb5bc0743392f3b4264040f8f1e1a38fbb5bc0629a8ea5b426404075e2170390bb5bc014252191b62640407497c45991bb5bc01a44b5d2b5264040c80be9f090bb5bc01b92a4b5b3264040756c4e6f90bb5bc01beec8fdb3264040c80e852a90bb5bc004e04499b2264040d45d7e4c90bb5bc034f44f70b126404075b405df8fbb5bc034c63d4cb1264040c2db831090bb5bc05f1d119daf264040ff6f36678ebb5bc0dce2d011af264040b764b03d8ebb5bc01d700278b026404006f4c29d8bbb5bc0a0de8c9aaf2640406bd3d85e8bbb5bc0468d53beb12640406b436a7f8cbb5bc0f81d1e1db22640409a99f4528cbb5bc0aa1e7a9cb32640407cf0daa58dbb5bc09266e20cb4264040cf053fbb8dbb5bc015037f53b3264040",-110.93058557,32.30233100)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))

def pwalls(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized walls (~3.5m panels) so openings render legibly, no shard quads
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1,mat=mat); s.seg((b,v0),(a,v0),h0,h1,mat=mat)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1,mat=mat); s.seg((u0,b),(u0,a),h0,h1,mat=mat)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.2)
    # Stage 5 fix: arched south entry in its shed-gabled mass with steep
    # stair + stepped plastered stair wall legible; tapered stepped
    # buttresses; porch split either side of entry; chamfered wing ends
    # suggesting radiating wings.
    pwalls(s,-7,7,-6,6,0,5.0); s.roof_hip(-7,7,-6,6,5.0,7.0,3.2,over=0.35)
    pwalls(s,7,15,-5,4,0,4.4); s.roof_gable(7,15,-5,4,4.4,6.1,axis='u',over=0.35)
    pwalls(s,-15,-7,0,8,0,4.2); s.roof_gable(-15,-7,0,8,4.2,5.8,axis='u',over=0.35)
    s.seg((15,-5),(13.8,-6.2),0,4.4); s.seg((-15,8),(-13.8,9.2),0,4.2)  # chamfers
    for (a,b) in [(-7,-2.1),(2.1,7)]:  # south wrap porch either side of entry
        s.roof_hip(a,b,-9.5,-6,3.3,4.3,1.6,over=0.25)
        s.box(a,b,-9.5,-6,0,0.3,mat='trim')
    for u in (-6.4,-4.2,4.2,6.4): s.column(u,-9.2,0,3.3,0.14,mat='accent')
    # entry mass + arched screened plank door + plate glass west
    pwalls(s,-2.1,2.1,-8.6,-6,0.9,3.9)
    s.roof_gable(-2.1,2.1,-8.6,-6,3.9,4.75,axis='v',over=0.3)
    s.win(((-2.1,-8.6),(2.1,-8.6)),0.5,1.8,1.0,3.55,'arch')
    s.win(((7,-6),(-7,-6)),0.30,2.0,1.1,3.3)   # plate glass flanking entry
    s.win(((7,-6),(-7,-6)),0.72,2.2,0.7,3.5)
    for k in range(6):  # steep stair descending south, stepped sidewall east
        v=-8.6-k*0.62; h=0.95-k*0.16
        s.box(-1.15,1.15,v-0.62,v,0,h,mat='trim')
        s.box(1.15,1.62,v-0.62,v,0,h+0.95,mat='wall')       # stepped plastered wall
        s.box(1.08,1.70,v-0.62,v,h+0.95,h+1.08,mat='roof')  # tile cap per step
    for seg in (((7,-5),(15,-5)),((-7,8),(-15,8)),((-7,6),(7,6))):
        for t in (0.2,0.45,0.7,0.9): s.win(seg,t,1.15,1.2,3.5)
    for (u,v) in [(14.7,-4.7),(14.7,3.7),(-14.7,7.7),(6.8,-5.7)]:  # tapered buttresses
        for k in range(3):
            d=0.95-k*0.26
            s.prism([(u-d,v-d),(u+d,v-d),(u+d,v+d),(u-d,v+d)],0,1.15+k*1.0,mat='wall',cap='roof')
    s.chimney(4.5,2.5,5.6,TOTAL,0.95)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 7.4m from nomination stories/dimensions and photo/text proportion; Overture height 4.1230645179748535 not used as sole source.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

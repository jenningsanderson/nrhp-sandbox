#!/usr/bin/env python3
"""Johnson, Donald S. and Elizabeth E., House (100003014), 5165 N Camino St., Tucson.
Evidence: 1931 Joesler Spanish Revival one-story stuccoed mud-adobe, elongated U-plan NW-SE, low-pitched exposed-beam gabled red barrel mission-tile roofs + flat parapet former garage, steel casements, enclosed Arizona Room porch NE centre flanked by front gables, decorative buttresses, protruding vigas, sculptural chimneys, hand-carved doors. Section 7 read; Photos stub, text-only.
MATCH: score 90.0 point-in-footprint, area 553.4m2, no near rival; U masses shrunk centred. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 38m at -10deg, v depth 19m; openings on modelled walls, panelized walls/roofs.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100003014"; NAME='Johnson, Donald S. and Elizabeth E., House'; GERS="261b6311-8401-4568-8bd5-4998fe772354"
ANG=-10; EAVE=4.0; TOTAL=6.0; W=38; D=19
WALL=[0.92, 0.86, 0.74, 1]; ROOF=[0.62, 0.32, 0.2, 1]; ACCENT=[0.13, 0.17, 0.19, 1]; TEXTURE="stucco"
ANCHOR=(-110.93331609,32.30031140)
FOOTPRINTS=[
 {'gersId': '261b6311-8401-4568-8bd5-4998fe772354', 'version': 2, 'outline': [[-110.9333363, 32.3003761], [-110.9335371, 32.3004431], [-110.9335914, 32.3003269], [-110.9334147, 32.3002679], [-110.9334257, 32.3002443], [-110.9332842, 32.3001971], [-110.933251, 32.3002682], [-110.9331511, 32.3002349], [-110.9330992, 32.3003461], [-110.933178, 32.3003724], [-110.9332089, 32.3003062], [-110.9332902, 32.3003333], [-110.9333002, 32.300312], [-110.9333573, 32.3003311], [-110.9333363, 32.3003761]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000db2a2dc8bbbb5bc001005bb97226404092866412bfbb5bc0896764eb74264040ebb424f6bfbb5bc0f6cda21c71264040c3860211bdbb5bc0f144b52d6f264040bdaf253fbdbb5bc0bca7bc676e264040e837a7edbabb5bc0516dcbdb6c26404065fd6662babb5bc0af8339306f2640407e2e64bfb8bb5bc0154fe2186e2640401ffbb4e5b7bb5bc0967db2bd7126404030d63730b9bb5bc07e4f519a722640408375d2b1b9bb5bc09de4fd6e7026404059abd106bbbb5bc02bb35252712640406b16c330bbbb5bc0554ca59f70264040e7be4120bcbb5bc0613cde3f71264040db2a2dc8bbbb5bc001005bb972264040",-110.93331609,32.30031140)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def pwalls(s,u0,u1,v0,v1,h0,h1):
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1); s.seg((b,v0),(a,v0),h0,h1)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1); s.seg((u0,b),(u0,a),h0,h1)
def flat(s,u0,u1,v0,v1,h):
    n=max(1,int(abs(u1-u0)/3.0))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        s.box(a,b,v0,v1,h-0.18,h,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.4)
    # Stage 1 massing / Stage 2 openings / Stage 3 materials+features (final model)

    pwalls(s,-19,-11,-7,7,0,3.6); flat(s,-19,-11,-7,7,3.6)  # former garage flat parapet
    pwalls(s,-11,0,-8,8,0,4.0); s.roof_gable(-11,0,-8,8,4.0,6.0,axis='v',over=0.5)
    pwalls(s,0,10,-6,6,0,3.7); s.roof_gable(0,10,-6,6,3.7,5.5,axis='u',over=0.5)
    pwalls(s,10,19,-8,8,0,4.0); s.roof_gable(10,19,-8,8,4.0,6.0,axis='v',over=0.5)
    # Arizona room enclosed porch attached +v centre
    pwalls(s,1,9,6,9.5,0,3.1); flat(s,1,9,6,9.5,3.25)
    for t in (0.25,0.75): s.win(((1,9.5),(9,9.5)),t,2.0,0.7,2.8)
    s.win(((1,9.5),(9,9.5)),0.5,1.6,0.2,2.8,'door')
    for seg in (((-11,8),(0,8)),((10,8),(19,8))):
        for t in (0.3,0.7): s.win(seg,t,1.25,1.0,3.2)
    for seg in (((-11,-8),(0,-8)),((0,-6),(10,-6)),((10,-8),(19,-8)),((-19,-7),(-11,-7))):
        for t in (0.25,0.55,0.85): s.win(seg,t,1.2,1.0,3.1)
    s.win(((-19,7),(-11,7)),0.35,1.7,0.2,2.9,'arch'); s.win(((-19,7),(-11,7)),0.75,1.1,1.1,2.9)
    for u,v in ((-18.4,7.4),(-11.6,7.4),(18.4,7.4),(18.4,-7.4),(-5,-8.4)):
        s.prism([(u-0.75,v-0.75),(u+0.75,v-0.75),(u+0.75,v+0.75),(u-0.75,v+0.75)],0,3.0,mat='wall',cap='roof')
    s.chimney(-5.5,0,5.2,6.9,0.95); s.chimney(14.5,0,5.2,6.9,0.95)
    for u in (-8,-4,12,16): s.box(u-0.09,u+0.09,8,8.6,3.55,3.73,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 6.0m from nomination stories/dimensions and text proportion; Overture height 4.521708965301514 not used as sole source.",photo_credit="NRHP nomination / substitute evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

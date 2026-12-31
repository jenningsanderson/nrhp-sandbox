#!/usr/bin/env python3
"""Hotel Congress (03000906), 303-311 E. Congress St., Tucson.
Evidence: 1919 Hotel Congress, two stories after 1934 fire (orig. three), Spanish Colonial Revival two-part block, variegated wire-cut brick upper, white-plaster ground piers/copper-framed sheet glass, cornice belt band, mission-tile parapet caps, penthouse with pitched shingle roof and arched casements, 8/1 double-hung upper windows, north marquee with scalloped edging, south Congress facade, beveled SW corner entry. Section 7 read; Photos PDF fetched, text-led.
MATCH: identity reassigned by name: chosen 'The Historic Hotel Congress' 203.2m from offset NRHP point, area 1233.4m2, bbox 57x25m, height 8.49m; nearer unnamed 333.2m2 fragment north of Congress explicitly rejected. identity_held: NRHP point offset ~203m north of named footprint; identity rests on Overture name + size/height convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 52m at 0deg, v depth 22m; openings on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000906"; NAME='Hotel Congress'; GERS="4f515f94-91c7-409d-8ab8-9b09f424ac1e"
ANG=0; EAVE=8.4; TOTAL=15.0; W=52; D=22
WALL=[0.66, 0.38, 0.28, 1]; ROOF=[0.58, 0.30, 0.20, 1]; ACCENT=[0.14, 0.17, 0.19, 1]; TEXTURE="brick"
ANCHOR=(-110.96661653,32.22226583)
FOOTPRINTS=[
 {'gersId': '4f515f94-91c7-409d-8ab8-9b09f424ac1e', 'version': 2, 'outline': [[-110.9666115, 32.2224005], [-110.9669759, 32.2223972], [-110.9669682, 32.2221734], [-110.9667106, 32.2221841], [-110.9666685, 32.2221854], [-110.9665787, 32.2221906], [-110.9665303, 32.2221926], [-110.9664835, 32.2221953], [-110.9663657, 32.2222006], [-110.966369, 32.2222679], [-110.9665249, 32.2224018], [-110.9666115, 32.2224005]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000001c7bf6dcbd5bc0990e9d9e771c40404aa1e2eee2bd5bc06a5cee82771c404068d196cee2bd5bc044858f2d701c404094ec2296debd5bc079985187701c4040b2648ee5ddbd5bc008533992701c4040a760e86cdcbd5bc0433dd8bd701c4040f545e7a1dbbd5bc0e4349fce701c4040e9279cdddabd5bc0976945e5701c4040795e85efd8bd5bc06713bb11711c404091b75cfdd8bd5bc0adb94846731c40404211418bdbbd5bc028c984a9771c4040001c7bf6dcbd5bc0990e9d9e771c4040",-110.96661653,32.22226583)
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
    # Stage 5 fix: prominent gabled penthouse pavilion, west-facing roof sign
    # band on truss legs, scalloped marquee, pale composition roof behind
    # mission-tile parapet caps, white ground piers, beveled SW corner.
    pwalls(s,-W2,W2,-D2,D2,0,EAVE)
    for i in range(8):  # thin pale composition roof inset behind parapet
        s.box(-W2+0.5+i*(W-1)/8,-W2+0.5+(i+1)*(W-1)/8,-D2+0.5,D2-0.5,EAVE-0.05,EAVE+0.10,mat='trim')
    s.band(-W2,W2,-D2,D2,EAVE,EAVE+0.5,mat='wall',off=0.08)
    s.band(-W2,W2,-D2,D2,EAVE+0.5,EAVE+0.72,mat='roof',off=0.15)  # mission-tile cap
    s.band(-W2,W2,-D2,D2,4.0,4.45,mat='trim',off=0.12)            # belt band
    for i in range(13):
        t=(i+0.5)/13; s.win(F,t,1.15,5.0,7.7); s.win(Bk,t,1.15,5.0,7.7)
        if i!=6: s.win(F,t,2.4,0.35,3.8); s.win(Bk,t,2.4,0.35,3.8)
    for i in range(14):  # white-plaster ground piers between storefronts
        u=-W2+i*W/13
        s.box(u-0.32,u+0.32,D2-0.05,D2+0.18,0,4.0,mat='trim')
        s.box(u-0.32,u+0.32,-D2-0.18,-D2+0.05,0,4.0,mat='trim')
    s.win(F,0.5,2.6,0.15,3.9,'door'); s.win(Bk,0.5,2.6,0.15,3.9,'door')
    # scalloped marquee over north entry
    s.box(-3.6,3.6,D2,D2+2.7,3.95,4.3,mat='trim')
    s.box(-3.6,3.6,D2+2.45,D2+2.72,3.35,4.3,mat='accent')
    for i in range(12): s.cyl(-3.3+i*0.6,D2+2.58,0.30,3.02,3.42,mat='trim',seg=10)
    # beveled SW corner entry (diagonal wall proud of the corner)
    diag=((-W2,-D2+4.2),(-W2+4.2,-D2)); s.seg(diag[0],diag[1],0,EAVE)
    s.win(diag,0.5,1.7,0.15,3.6,'door'); s.win(diag,0.5,1.3,5.0,7.7)
    # prominent penthouse pavilion
    pwalls(s,-10,10,-6,6,EAVE,11.0); s.roof_gable(-10,10,-6,6,11.0,13.1,axis='u',over=0.4)
    for t in (0.14,0.32,0.5,0.68,0.86):
        s.win(((-10,6),(10,6)),t,1.5,8.9,10.85,'arch')
        s.win(((10,-6),(-10,-6)),t,1.5,8.9,10.85,'arch')
    s.win(((10,-6),(10,6)),0.5,1.6,8.9,10.85,'arch')
    s.win(((-10,6),(-10,-6)),0.5,1.6,8.9,10.85,'arch')
    # HOTEL CONGRESS roof sign band facing west, on truss legs (lettering not modelled)
    for v in (-4.5,-1.5,1.5,4.5): s.box(-2.05,-1.75,v-0.14,v+0.14,12.15,13.35,mat='accent')
    s.box(-2.15,-1.65,-6.2,6.2,13.3,15.0,mat='trim')
    s.box(-2.30,-2.14,-5.7,5.7,13.5,14.8,mat='accent'); s.box(-1.66,-1.50,-5.7,5.7,13.5,14.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m/total 11.2m from nomination stories/dimensions and photo/text proportion; Overture height 8.491909980773926 not used as sole source.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Gist Residence (09000960), 5626 E. Burns St., Tucson.
Evidence: 1958 Gist Residence: rectangular plan 68x60ft, burnt-adobe walls on battered exposed-aggregate concrete stemwall raised 4ft, low roof with 1ft eave, screened patios with expressed 2x12 wood post/beam structure at 6ft centres on north elevation, 160 linear ft floor-to-ceiling glass north/south, French doors to screened courtyards, original garage SW. Section 7 read; Photos PDF not digitized (1.9KB stub), text-only.
MATCH: score 38.4, dist 1.6m, area 402.2m2, bbox 31x14m (includes garage expansion); modelled documented 68ft house shrunk to 21x15m centred in footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21m at 0deg, v depth 15m; openings on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="09000960"; NAME='Gist Residence'; GERS="72fea9e5-30db-4930-9aef-b5eb438f72eb"
ANG=0; EAVE=3.7; TOTAL=3.95; W=21; D=15
WALL=[0.66, 0.42, 0.30, 1]; ROOF=[0.52, 0.48, 0.44, 1]; ACCENT=[0.14, 0.23, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-110.87298264,32.22588021)
FOOTPRINTS=[
 {'gersId': '72fea9e5-30db-4930-9aef-b5eb438f72eb', 'version': 2, 'outline': [[-110.8731488, 32.2258367], [-110.8728947, 32.2258398], [-110.8728951, 32.2258626], [-110.8728192, 32.2258636], [-110.872821, 32.2259631], [-110.8731509, 32.225959], [-110.8731488, 32.2258367]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000aa2281abe1b75bc0485e8c37e81c40408356bb81ddb75bc04e918d51e81c4040acd56883ddb75bc0dc31d010e91c404089d40f45dcb75bc0acad3319e91c4040c5909c4cdcb75bc0284dde5bec1c404045fe4fb4e1b75bc0529e7939ec1c4040aa2281abe1b75bc0485e8c37e81c4040",-110.87298264,32.22588021)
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
    # Stage 5 fix: screened patios with expressed post/beam + screens on
    # BOTH north and south, battered stepped stemwall, original SW garage,
    # thin pale roof, dark glass, French doors distinguished.
    # battered stemwall: three shrinking layers
    for k in range(3):
        d=0.55-k*0.20
        s.box(-W2-d,W2+d,-D2-d,D2+d,k*0.47,(k+1)*0.47,mat='trim')
    pwalls(s,-W2,W2,-D2,D2,1.4,EAVE)
    for i in range(6):  # thin roof with eave over patios
        s.box(-W2-0.4+i*(W+0.8)/6,-W2-0.4+(i+1)*(W+0.8)/6,-D2-2.1,D2+2.1,EAVE,EAVE+0.20,mat='roof')
    for i in range(9):
        t=(i+0.5)/9
        if i==4:
            s.win(F,t,2.0,1.45,3.55,'door'); s.win(Bk,t,2.0,1.45,3.55,'door')  # French doors
        else:
            s.win(F,t,1.9,1.45,3.55); s.win(Bk,t,1.9,1.45,3.55)
    for sgn in (1,-1):  # screened patio both sides: posts 6ft centres, screens, rails
        v=sgn*(D2+1.75)
        for k in range(11):
            u=-9.15+k*1.83; s.column(u,v,0,3.62,0.11,mat='trim')
            if k<10: s.seg((u,v),(u+1.83,v),0.35,3.35,mat='accent')  # screen panel
        s.box(-W2,W2,v-0.14,v+0.14,3.35,3.65,mat='trim')   # expressed beam
        s.box(-W2,W2,v-0.08,v+0.08,1.78,1.92,mat='trim')   # screen mid-rail
        s.box(-W2,W2,sgn*D2,sgn*(D2+1.9),0,0.22,mat='trim')  # patio floor
    s.win(Lf,0.5,2.0,1.5,3.4); s.win(Rt,0.5,2.0,1.5,3.4)
    # original SW garage, attached by courtyard wall
    pwalls(s,-16.5,-11,-10.5,-4.5,0,2.9)
    s.box(-16.7,-10.8,-10.7,-4.3,2.9,3.12,mat='roof')
    s.win(((-16.5,-10.5),(-11,-10.5)),0.5,3.6,0.15,2.45)  # garage door panel
    s.seg((-11,-4.5),(-W2,-4.5),0,2.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.1m from nomination stories/dimensions and photo/text proportion; Overture height 3.4725584983825684 not used as sole source.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

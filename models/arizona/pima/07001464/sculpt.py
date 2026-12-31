#!/usr/bin/env python3
"""Curley School (07001464), 201 Esperanza School, Ajo.
Evidence: Curley School Building One (1919, wings 1926-28): three-story Spanish Colonial Revival, textured stucco hollow clay-tile walls, red terra-cotta barrel-tile gable roofs, central east three-pavilion facade, cast-stone frontispiece with double doors/balcony above, bell tower (open belfry/decorated shaft/half-dome cap) above roofline, banks of five large 12/12 windows per classroom on angled north/south wings, west arcade. Section 7 read; Photos PDF fetched, text-led. Campus has 6 components; matched footprint is Building One mass.
MATCH: score 68.7, dist 1.3m, polygon-overlap 1.00, area 2248.0m2, bbox 107x110m (merged campus mass); modelled Building One central pavilion+wings shrunk centred, other campus buildings not modelled. identity_held: complex footprint merges campus buildings; model is Building One only. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 64m at 0deg, v depth 44m; openings on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07001464"; NAME='Curley School'; GERS="61bf44e3-471b-4cba-8043-e89737a7e9ac"
ANG=0; EAVE=10.5; TOTAL=19.4; W=64; D=44
WALL=[0.88, 0.80, 0.68, 1]; ROOF=[0.62, 0.30, 0.20, 1]; ACCENT=[0.15, 0.19, 0.21, 1]; TEXTURE="stucco"
ANCHOR=(-112.86542033,32.37142321)
FOOTPRINTS=[
 {'gersId': '61bf44e3-471b-4cba-8043-e89737a7e9ac', 'version': 2, 'outline': [[-112.8656489, 32.3719131], [-112.8658796, 32.3719063], [-112.8658581, 32.3715823], [-112.8657615, 32.3715755], [-112.8657562, 32.3715325], [-112.8655309, 32.3712221], [-112.8652627, 32.3710568], [-112.8650379, 32.3709709], [-112.8649193, 32.3709254], [-112.864745, 32.371238], [-112.8648469, 32.3712901], [-112.8649837, 32.371059], [-112.865201, 32.3711451], [-112.8654638, 32.3712946], [-112.8656543, 32.371571], [-112.8655604, 32.3715687], [-112.8655719, 32.3716393], [-112.8656552, 32.3716372], [-112.8656489, 32.3719131]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001300000060d4a4ca66375cc01cba34d99a2f4040821145926a375cc093d629a09a2f4040829e17386a375cc0e0224102902f4040b328eca268375cc0573f36c98f2f4040cb53b18c68375cc0587380608e2f40405b4bb7db64375cc0b686ad34842f4040b7bccd7660375cc0ad7a0aca7e2f40403c93ecc75c375cc044a275f97b2f404078cb7ad65a375cc0bb20c77b7a2f40404a9869fb57375cc027840eba842f404002e3cfa659375cc00f6a1a6f862f4040adc497e45b375cc078f17edc7e2f4040dbdd03745f375cc00b49c1ae812f4040cd3747c263375cc03817da94862f404013094be166375cc02e9276a38f2f40409dad725765375cc0ce5b2b908f2f40408bb5ae8765375cc044b467e0912f4040316711e566375cc00ffdc9ce912f404060d4a4ca66375cc01cba34d99a2f4040",-112.86542033,32.37142321)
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
    # Stage 5 fix: prominent open belfry with half-dome cap well above the
    # central pavilion; dark glass; classroom window banks of five; east
    # three-pavilion facade; wings shortened.
    def pgable(u0,u1,v0,v1,eave,ridge,axis):
        # panelized gable strips so painter-sorted render keeps tower legible
        if axis=='v':
            um=(u0+u1)/2
            for i in range(10):
                a=v0+(v1-v0)*i/10; b=v0+(v1-v0)*(i+1)/10
                s.B.roof_quad('roof',(s.T(u0-0.4,a),eave),(s.T(u0-0.4,b),eave),(s.T(um,b),ridge),(s.T(um,a),ridge))
                s.B.roof_quad('roof',(s.T(u1+0.4,b),eave),(s.T(u1+0.4,a),eave),(s.T(um,a),ridge),(s.T(um,b),ridge))
            for v in (v0,v1):
                s.B.roof_quad('wall',(s.T(u0,v),eave),(s.T(u1,v),eave),(s.T(um,v),ridge),(s.T(um,v),ridge))
        else:
            vm=(v0+v1)/2
            for i in range(10):
                a=u0+(u1-u0)*i/10; b=u0+(u1-u0)*(i+1)/10
                s.B.roof_quad('roof',(s.T(a,v0-0.4),eave),(s.T(b,v0-0.4),eave),(s.T(b,vm),ridge),(s.T(a,vm),ridge))
                s.B.roof_quad('roof',(s.T(b,v1+0.4),eave),(s.T(a,v1+0.4),eave),(s.T(a,vm),ridge),(s.T(b,vm),ridge))
            for u in (u0,u1):
                s.B.roof_quad('wall',(s.T(u,v0),eave),(s.T(u,v1),eave),(s.T(u,vm),ridge),(s.T(u,vm),ridge))
    pwalls(s,6,22,-14,14,0,EAVE); pgable(6,22,-14,14,EAVE,13.2,'v')
    pwalls(s,-20,6,8,22,0,9.6); pgable(-20,6,8,22,9.6,12.2,'u')
    pwalls(s,-20,6,-22,-8,0,9.6); pgable(-20,6,-22,-8,9.6,12.2,'u')
    # east three pavilions: proud centre frontispiece + side pavilions
    pwalls(s,22,23.3,-4.2,4.2,0,10.9); s.band(22,23.3,-4.2,4.2,10.55,10.9,mat='trim',off=0.10)
    pwalls(s,21,22.1,8,14,0,10.2); pwalls(s,21,22.1,-14,-8,0,10.2)
    EF=((23.3,-4.2),(23.3,4.2))
    s.win(EF,0.5,3.0,3.2,6.4,'door'); s.win(EF,0.5,2.2,7.6,10.3,'arch')
    s.box(23.3,24.9,-2.2,2.2,6.9,7.25,mat='trim'); s.rail(((24.8,-2.2),(24.8,2.2)),7.25,8.15,n=7)
    s.steps(EF,0.5,w=5.0,top=3.2,n=6)
    for seg in (((22.1,8),(22.1,14)),((22.1,-14),(22.1,-8))):
        for h0,h1 in ((1.0,3.4),(4.4,6.9),(7.8,9.9)):
            for t in (0.3,0.7): s.win(seg,t,1.4,h0,h1)
    # bell tower: decorated shaft, OPEN belfry, half-dome cap, finial
    pwalls(s,10.6,17.4,-3.4,3.4,11.3,13.1)
    s.band(10.6,17.4,-3.4,3.4,12.75,13.1,mat='trim',off=0.12)
    for (u,v) in [(11,-3),(11,3),(17,-3),(17,3)]: s.column(u,v,13.1,16.2,0.30)
    for seg in [((11,3),(17,3)),((17,-3),(11,-3)),((17,3),(17,-3)),((11,-3),(11,3))]:
        s.win(seg,0.5,3.4,13.45,15.95,'arch')  # dark open belfry arch each face
    s.box(10.5,17.5,-3.6,3.6,16.2,16.65,mat='trim')       # entablature
    s.cyl(14,0,3.65,16.65,17.25,mat='roof',seg=18)        # half-dome drum
    s.cone(14,0,3.65,17.25,18.85,mat='roof',seg=18)       # half-dome cap
    s.column(14,0,18.85,19.4,0.07,mat='accent')           # finial (starburst removed)
    # banks of five 12/12 windows per classroom, three classrooms per wing
    for seg in (((-20,22),(6,22)),((6,-22),(-20,-22))):
        for h0,h1 in ((1.0,3.2),(4.2,6.6),(7.4,9.2)):
            for c in (-15.5,-7,1.5):
                for k in range(5):
                    u=c-2.5+k*1.25; t=(u+20)/26 if seg[0][0]==-20 else (6-u)/26
                    s.win(seg,t,0.95,h0,h1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 16.0m from nomination stories/dimensions and photo/text proportion; Overture height 5.733939170837402 not used as sole source.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

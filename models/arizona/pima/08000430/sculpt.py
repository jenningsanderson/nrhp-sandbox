#!/usr/bin/env python3
"""Catalina American Baptist Church (08000430), 1900 N. Country Club Rd., Tucson.
Evidence: 1960-61 Catalina American Baptist sanctuary: diamond plan 108ft long N-S x 54ft wide at centre, thin-shell concrete hyperbolic-paraboloid roof from near floor at centre to >30ft at each end, exposed-aggregate concrete side walls near centre, 5 steel columns at each end, steel-framed glass window walls, small flat-roof trapezoidal auxiliaries east. Section 7 read; Photos PDF fetched, text-led.
MATCH: identity reassigned by exact name + documented diamond dimensions: chosen 'Catalina American Baptist Church' 178.5m from NRHP point, area 275.2m2, bbox 18x32m matching 108x54ft diamond (area ~272m2); point-in-footprint 529.9m2 candidate rejected as 2005 multipurpose complex/offset-point building. identity_held: NRHP point offset ~179m from named sanctuary footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.5m at 0deg, v depth 33m; openings on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="08000430"; NAME='Catalina American Baptist Church'; GERS="65af797c-60ad-4bc6-9eed-e954550730b2"
ANG=0; EAVE=9.0; TOTAL=9.2; W=16.5; D=33
WALL=[0.72, 0.68, 0.60, 1]; ROOF=[0.80, 0.78, 0.72, 1]; ACCENT=[0.12, 0.21, 0.25, 1]; TEXTURE="stucco"
ANCHOR=(-110.92658851,32.24534714)
FOOTPRINTS=[
 {'gersId': '65af797c-60ad-4bc6-9eed-e954550730b2', 'version': 2, 'outline': [[-110.9265183, 32.2453756], [-110.9266112, 32.2455211], [-110.9267053, 32.2453751], [-110.9266016, 32.2452353], [-110.9265925, 32.245258], [-110.9265724, 32.2452893], [-110.9265183, 32.2453756]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000506969134cbb5bc0429eb877681f4040de0610994dbb5bc02d7d433c6d1f4040e921bf234fbb5bc059e08673681f4040f61acc704dbb5bc091a9ccde631f4040020ea14a4dbb5bc08b8a389d641f404014d852f64cbb5bc085c7c8a3651f4040506969134cbb5bc0429eb877681f4040",-110.92658851,32.24534714)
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
    # Stage 5 fix: steel-framed glass window walls legible on all four
    # diamond edges, rising to the shell; aggregate side walls at centre;
    # auxiliaries shrunk to small trapezoidal subordinate blocks; shell
    # end points moderated.
    def shell_h(v): return 2.8+6.2*(abs(v)/D2)**1.7
    pts=[(0,-D2),(W2,0),(0,D2),(-W2,0)]
    for e in range(4):  # glass walls, panelized, height follows shell
        p,q=pts[e],pts[(e+1)%4]
        for i in range(8):
            a=(p[0]+(q[0]-p[0])*i/8,p[1]+(q[1]-p[1])*i/8)
            b=(p[0]+(q[0]-p[0])*(i+1)/8,p[1]+(q[1]-p[1])*(i+1)/8)
            s.seg(a,b,0.15,shell_h((a[1]+b[1])/2)-0.12,mat='accent')
            s.column(a[0],a[1],0,shell_h(a[1])-0.1,0.07,mat='trim')  # steel mullions
    for i in range(12):  # hypar-like shell, moderated ends
        v0=-D2+i*D/12; v1=-D2+(i+1)*D/12
        w0=max(0.25,W2*(1-abs(v0)/D2)); w1=max(0.25,W2*(1-abs(v1)/D2))
        s.B.roof_quad('roof',(s.T(-w0,v0),shell_h(v0)),(s.T(w0,v0),shell_h(v0)),
                      (s.T(w1,v1),shell_h(v1)),(s.T(-w1,v1),shell_h(v1)))
    for sgn in (1,-1):  # five steel columns at each end
        for u in (-3.2,-1.6,0,1.6,3.2):
            v=sgn*(D2-2.2-abs(u)*0.55); s.column(u,v,0,shell_h(v)-0.15,0.11,mat='trim')
    for u in (-W2+0.35,W2-0.35):  # exposed-aggregate side walls near centre
        for v0,v1 in ((-4.2,-0.4),(0.4,4.2)): s.box(u-0.45,u+0.45,v0,v1,0,3.3,mat='wall')
    s.win(((-3,-D2+3),(3,-D2+3)),0.5,2.4,0.15,2.9,'door')
    # small trapezoidal auxiliaries east, subordinate, flat roofs
    s.prism([(5.8,-9.2),(10.3,-8.2),(10.3,-3.6),(6.8,-3.0)],0,2.7,mat='wall',cap='roof')
    s.prism([(6.8,3.0),(10.3,3.6),(10.3,8.2),(5.8,9.2)],0,2.7,mat='wall',cap='roof')
    s.win(((10.3,-8.2),(10.3,-3.6)),0.5,1.8,0.2,2.3,'door')
    s.win(((10.3,3.6),(10.3,8.2)),0.5,2.2,0.9,2.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 10.2m from nomination stories/dimensions and photo/text proportion; Overture height None not used as sole source.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

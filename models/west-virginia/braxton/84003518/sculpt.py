#!/usr/bin/env python3
"""Windy Run Grade School (Jct. of CR 38 and CR 19/48, Telsa).
Evidence: 1889 one-room school, 24 ft wide x 28 ft deep, white frame, 5-inch weatherboard, standing-seam metal gable roof, side walls 3 bays each, three broad 6/6 double-hung windows per side, plain mouldings/corner/frieze boards, transom front door under single-bay gabled porch, central stove chimney. Photo viewed: small white gabled school in meadow.
MATCH: Top score 90 point-in-footprint, 75.9 m2, 7.6x10.1 m frame vs documented 7.3x8.5 m - converges (porch included). Accepted.
Frame u at 3 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="84003518"; NAME='Windy Run Grade School'; GERS="f5af5057-61ea-48d5-99f8-9514b8cebe2e"
ANG=3; EAVE=3.6; TOTAL=6.0
WALL=[0.94,0.92,0.87,1]; ROOF=[0.58,0.60,0.61,1]; ACCENT=[0.32,0.22,0.19,1]; TEXTURE='clapboard'  # accent=dark glass/stove chimney (stage-5)
ANCHOR=(-80.723860525, 38.599181025)
FOOTPRINTS=[
 {'gersId': 'f5af5057-61ea-48d5-99f8-9514b8cebe2e', 'version': 4, 'outline': [[-80.7238202, 38.5992282], [-80.7239068, 38.5992247], [-80.7239009, 38.5991339], [-80.7238142, 38.5991373], [-80.7238202, 38.5992282]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000cacbf511532e54c0a4eb7882b34c434087d62f7d542e54c04bba1c65b34c4340e1c27064542e54c064366d6bb04c43405958cbf8522e54c029a8f287b04c4340cacbf511532e54c0a4eb7882b34c4340",-80.723860525,38.599181025)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.3])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.3)
    def W(seg,ts,w,h0,h1,kind='rect',mat='accent'):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)

    def hip(u0,u1,v0,v1,eave,ridge,inset,over=0.3,n=12):
        u0-=over;u1+=over;v0-=over;v1+=over
        if (u1-u0)>=(v1-v0):
            vm=(v0+v1)/2;a,b=u0+inset,u1-inset
            for i in range(n):
                t0,t1=i/n,(i+1)/n
                s.B.roof_quad('roof',(s.T(u0+(u1-u0)*t0,v0),eave),(s.T(u0+(u1-u0)*t1,v0),eave),(s.T(a+(b-a)*t1,vm),ridge),(s.T(a+(b-a)*t0,vm),ridge))
                s.B.roof_quad('roof',(s.T(u1-(u1-u0)*t0,v1),eave),(s.T(u1-(u1-u0)*t1,v1),eave),(s.T(b-(b-a)*t1,vm),ridge),(s.T(b-(b-a)*t0,vm),ridge))
                s.B.g.triangle('roof',P(s.T(u1,v0+(v1-v0)*t0),eave),P(s.T(u1,v0+(v1-v0)*t1),eave),P(s.T(b,vm),ridge))
                s.B.g.triangle('roof',P(s.T(u0,v1-(v1-v0)*t0),eave),P(s.T(u0,v1-(v1-v0)*t1),eave),P(s.T(a,vm),ridge))
        else:
            um=(u0+u1)/2;a,b=v0+inset,v1-inset
            for i in range(n):
                t0,t1=i/n,(i+1)/n
                s.B.roof_quad('roof',(s.T(u1,v0+(v1-v0)*t0),eave),(s.T(u1,v0+(v1-v0)*t1),eave),(s.T(um,a+(b-a)*t1),ridge),(s.T(um,a+(b-a)*t0),ridge))
                s.B.roof_quad('roof',(s.T(u0,v1-(v1-v0)*t0),eave),(s.T(u0,v1-(v1-v0)*t1),eave),(s.T(um,b-(b-a)*t1),ridge),(s.T(um,b-(b-a)*t0),ridge))
                s.B.g.triangle('roof',P(s.T(u0+(u1-u0)*t0,v1),eave),P(s.T(u0+(u1-u0)*t1,v1),eave),P(s.T(um,b),ridge))
                s.B.g.triangle('roof',P(s.T(u1-(u1-u0)*t0,v0),eave),P(s.T(u1-(u1-u0)*t1,v0),eave),P(s.T(um,a),ridge))
    def gable(u0,u1,v0,v1,eave,ridge,axis='u',over=0.25,gmat='wall',n=10):
        if axis=='u':
            vm=(v0+v1)/2
            for i in range(n):
                a=u0-over+(u1-u0+2*over)*i/n;b=u0-over+(u1-u0+2*over)*(i+1)/n
                s.B.roof_quad('roof',(s.T(a,v0-over),eave),(s.T(b,v0-over),eave),(s.T(b,vm),ridge),(s.T(a,vm),ridge))
                s.B.roof_quad('roof',(s.T(b,v1+over),eave),(s.T(a,v1+over),eave),(s.T(a,vm),ridge),(s.T(b,vm),ridge))
            for u in (u0,u1):
                for i in range(6):
                    s.B.g.triangle(gmat,P(s.T(u,v0+(v1-v0)*i/6),eave),P(s.T(u,v0+(v1-v0)*(i+1)/6),eave),P(s.T(u,vm),ridge))
        else:
            um=(u0+u1)/2
            for i in range(n):
                a=v0-over+(v1-v0+2*over)*i/n;b=v0-over+(v1-v0+2*over)*(i+1)/n
                s.B.roof_quad('roof',(s.T(u1+over,a),eave),(s.T(u1+over,b),eave),(s.T(um,b),ridge),(s.T(um,a),ridge))
                s.B.roof_quad('roof',(s.T(u0-over,b),eave),(s.T(u0-over,a),eave),(s.T(um,a),ridge),(s.T(um,b),ridge))
            for v in (v0,v1):
                for i in range(6):
                    s.B.g.triangle(gmat,P(s.T(u0+(u1-u0)*i/6,v),eave),P(s.T(u0+(u1-u0)*(i+1)/6,v),eave),P(s.T(um,v),ridge))
    def sash(seg,ts,w,h0,h1,mat='accent'):
        hm=(h0+h1)/2
        for t in ts:
            s.win(seg,t,w,h0,hm-0.04,mat=mat); s.win(seg,t,w,hm+0.04,h1,mat=mat)

    # stage-5: open gabled porch (no cheeks), no unevidenced front/rear windows, 6/6 side sash
    s.walls(-3.65,3.65,-4.25,4.25,0,3.6)
    gable(-3.65,3.65,-4.25,4.25,3.6,6.0,axis='v',over=0.35)
    # standing-seam lines on both roof slopes
    for v in (-3.4,-2.0,-0.6,0.8,2.2,3.6):
        for sgn in (1,-1):
            s.B.roof_quad('accent',(s.T(sgn*3.95,v-0.035),3.63),(s.T(sgn*3.95,v+0.035),3.63),(s.T(0,v+0.035),6.03),(s.T(0,v-0.035),6.03))
    # open single-bay porch: floor, 4 posts, gabled roof, transom door visible
    s.box(-1.15,1.15,4.25,5.55,0,0.28,mat='trim')
    for u in (-1.0,1.0):
        s.column(u,5.4,0.28,2.72,r=0.09); s.column(u,4.45,0.28,2.72,r=0.09)
    gable(-1.15,1.15,4.25,5.55,2.72,3.62,axis='v',over=0.18)
    sash(((-3.65,-4.25),(-3.65,4.25)),[0.2,0.5,0.8],1.15,1.05,2.95)
    sash(((3.65,4.25),(3.65,-4.25)),[0.2,0.5,0.8],1.15,1.05,2.95)
    W(((-3.65,4.25),(3.65,4.25)),[0.5],1.1,0.28,2.55,'door')  # transom door under porch
    # corner boards + frieze
    for (u,v) in [(-3.65,-4.25),(3.65,-4.25),(-3.65,4.25),(3.65,4.25)]:
        s.box(u-0.11,u+0.11,v-0.11,v+0.11,0,3.6,mat='trim')
    s.band(-3.65,3.65,-4.25,4.25,3.28,3.6,mat='trim',off=0.07)
    s.chimney(0,0,5.2,6.55,w=0.55,mat='accent')
    s.steps(((-1.15,5.55),(1.15,5.55)),0.5,w=1.6,top=0.28,n=2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6/total 6.0 from one tall classroom story+gable; Overture height 1.0 implausible, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

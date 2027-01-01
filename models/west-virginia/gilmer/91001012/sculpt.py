#!/usr/bin/env python3
"""Little Kanawha Valley Bank (5 Howard St., Glenville).
Evidence: 1901 pressed-metal Classical Revival bank, single story rectangular box, low concrete foundation, flat roof, facade on short end: large fixed sash + canted entrance bay, single-pane door+transom under roof corner, concrete steps; long street side five double-hung windows even, rear two bays, other long side none; pressed metal imitating stone blocks, smooth facade fluted pilasters egg-and-dart capitals, broad false entablature 3 sides, dentil cornice, frieze name letters (not modelled), side Adamesque swag. Photo viewed facade.
MATCH: Top score 53.5 dist 11.5 m name exact 'Little Kanawha Valley Bank', 79.0 m2, 6.6x12.2 m - converges. Accepted (moved building, current lot).
Frame u at 39 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="91001012"; NAME='Little Kanawha Valley Bank'; GERS="84857c7a-5aa8-4dc1-afc8-334cad37fa7d"
ANG=39; EAVE=4.6; TOTAL=5.1
WALL=[0.85,0.83,0.77,1]; ROOF=[0.36,0.37,0.38,1]; ACCENT=[0.16,0.20,0.24,1]; TEXTURE='ashlar'
ANCHOR=(-80.83608275, 38.933646525)
FOOTPRINTS=[
 {'gersId': '84857c7a-5aa8-4dc1-afc8-334cad37fa7d', 'version': 1, 'outline': [[-80.8360982, 38.9337077], [-80.8361564, 38.933671], [-80.8360673, 38.9335854], [-80.8360091, 38.933622], [-80.8360982, 38.9337077]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000a54f06a2823554c0fec2e1bb83774340d4152296833554c09f1c05888277434052b06b20823554c0f482f4b97f77434023ea4f2c813554c0be69faec80774340a54f06a2823554c0fec2e1bb83774340",-80.83608275,38.933646525)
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

    # stage-5: false entablature on documented three sides only, thinned; side pilasters/swag/joints
    s.walls(-3.3,3.3,-6.1,6.1,0,0.45,mat='trim')
    s.walls(-3.2,3.2,-6.0,6.0,0.45,4.0)
    s.walls(-3.38,3.38,-6.18,6.18,4.0,4.62,sides='NEW')  # entablature: facade + both long sides, not rear
    s.seg((-3.38,6.18),(3.38,6.18),4.62,4.8,mat='trim',off=0.05)
    s.seg((-3.38,-6.18),(-3.38,6.18),4.62,4.8,mat='trim',off=0.05)
    s.seg((3.38,6.18),(3.38,-6.18),4.62,4.8,mat='trim',off=0.05)
    for _i in range(6): s.box(-3.0,3.0,-5.8+1.94*_i,-3.9+1.94*_i,4.62,4.78,mat='roof')  # inset flat roof
    s.prism([(1.2,6.0),(3.2,6.0),(3.2,4.6)],0.45,4.0,mat='wall',cap='roof')
    W(((-3.2,6.0),(1.2,6.0)),[0.5],2.4,0.9,3.6)
    W(((1.2,6.0),(3.2,4.6)),[0.5],1.05,0.45,3.25,'door')
    sash(((-3.2,-6.0),(-3.2,6.0)),[0.14,0.32,0.5,0.68,0.86],0.95,1.2,3.3)
    sash(((3.2,-6.0),(-3.2,-6.0)),[0.3,0.7],0.95,1.2,3.3)
    # facade pilasters with capitals; frieze lettering field left blank (lettering unmodelled)
    for u in (-3.0,-0.2,1.35):
        s.box(u-0.22,u+0.22,5.95,6.3,0.45,3.72,mat='trim')
        s.box(u-0.3,u+0.3,5.92,6.34,3.72,4.0,mat='trim')
    s.seg((-3.38,6.18),(3.38,6.18),4.12,4.5,mat='trim',off=0.06)  # blank frieze field
    s.brackets(((-3.45,6.3),(3.45,6.3)),4.62,n=10)
    # street-side pilasters between windows + Adamesque swag read + pressed-metal joints
    for v in (-4.9,-2.75,-0.6,1.55,3.7,5.6):
        s.box(-3.42,-3.18,v-0.18,v+0.18,0.45,4.0,mat='trim')
    W(((-3.2,-1.2),(-3.2,1.2)),[0.5],1.5,3.45,3.95,'disc',mat='trim')  # swag medallion read
    for h in (1.55,2.75):
        s.seg((-3.2,-6.0),(-3.2,6.0),h,h+0.06,mat='trim',off=0.04)
        s.seg((3.2,6.0),(3.2,-6.0),h,h+0.06,mat='trim',off=0.04)
    s.steps(((1.2,6.0),(3.2,4.6)),0.5,w=1.4,top=0.45,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6/total 5.1 (false entablature) from photo; Overture height null.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

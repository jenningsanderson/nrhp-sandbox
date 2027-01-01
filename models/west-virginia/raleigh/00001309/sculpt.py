#!/usr/bin/env python3
"""Beckley Feed and Hardware Company (405 Prince St., Beckley).
Evidence: 1935 glazed ceramic block 2-story older section flat profile street, angled sides, loading docks two sides, shed awning over door, multi-light wood windows, built-up tar roof; 1951 one-story brick wing wall of horizontal-light windows, centre double door, roof parapet signage (lettering not modelled); basement 133 ft long width 30-57 ft, sales+warehouse 7700 sq ft. Photo 1 viewed: long low storefront block.
MATCH: FLAGGED PARTIAL/FRAGMENTED: top score 34.2 dist 5.8 m only 183.9 m2 vs documented ~715 m2 main floor/40 m basement; 2nd candidate 321.1 m2 also fragment. Footprint is a fragment of the complex (split/demolished?). Modelled documented two-section form compressed into top footprint; do not treat as full extent. Judge verify identity/extent.
Frame u at 83 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="00001309"; NAME='Beckley Feed and Hardware Company'; GERS="8d119a06-c524-4707-a250-43ddde30acd7"
ANG=83; EAVE=7.0; TOTAL=7.6
WALL=[0.84,0.80,0.70,1]; ROOF=[0.56,0.32,0.24,1]; ACCENT=[0.20,0.21,0.22,1]; TEXTURE='ashlar'  # wall=glazed ceramic, roof-mat=1951 brick, accent=tar/glass (stage-5)
ANCHOR=(-81.1940704, 37.77366266666667)
FOOTPRINTS=[
 {'gersId': '8d119a06-c524-4707-a250-43ddde30acd7', 'version': 4, 'outline': [[-81.1940471, 37.7736163], [-81.1940423, 37.7736476], [-81.1939841, 37.7736421], [-81.1939738, 37.77371], [-81.19418, 37.7737296], [-81.1941951, 37.7736304], [-81.1940471, 37.7736163]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000008e1887446b4c54c08613e2db05e342409a2265306b4c54c07f5072e206e342406a5c493c6a4c54c086274fb406e34240f9d115116a4c54c0494be5ed08e342406362f3716d4c54c03df94f9209e34240c8e248b16d4c54c08098295206e342408e1887446b4c54c08613e2db05e34240",-81.1940704,37.77366266666667)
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

    # stage-5: PARTIAL fragment only - documented sub-volume, not full ~715 m2 extent (fit may stay <3)
    # 1935 glazed-ceramic section (rear) + 1951 brick wing front read; long-low proportions within fragment
    s.walls(-5.0,5.0,-7.5,2.0,0,6.4,mat='wall')
    s.walls(-5.0,5.0,2.0,9.5,0,4.1,mat='roof')  # 1951 brick wing
    for _i in range(6): s.box(-4.8,4.8,-7.3+1.6*_i,-5.85+1.6*_i,6.4,6.58,mat='accent')  # inset tar roof
    for _i in range(5): s.box(-4.8,4.8,2.2+1.48*_i,3.55+1.48*_i,4.1,4.26,mat='accent')
    s.band(-5.0,5.0,-7.5,2.0,6.4,7.05,mat='wall',off=0.07)  # parapet, ceramic section
    s.band(-5.0,5.0,2.0,9.5,4.1,5.15,mat='roof',off=0.07)  # signage parapet, brick wing
    s.seg((-5.0,9.5),(5.0,9.5),4.45,4.95,mat='trim',off=0.1)  # blank signage field, lettering unmodelled
    s.band(-5.0,5.0,-7.5,2.0,6.95,7.12,mat='trim',off=0.09)
    s.band(-5.0,5.0,2.0,9.5,5.05,5.22,mat='trim',off=0.09)
    # angled sides both flanks of older section
    s.prism([(5.0,-7.5),(6.1,-4.2),(5.0,-0.8)],0,6.4,mat='wall',cap='accent')
    s.prism([(-5.0,-0.8),(-6.1,-4.2),(-5.0,-7.5)],0,6.4,mat='wall',cap='accent')
    # 1951 front: horizontal-light window wall + centre double door = front read
    for u in (-3.9,-2.35,-0.8,0.8,2.35,3.9):
        if abs(u)>1.2:
            sash(((u-0.65,9.5),(u+0.65,9.5)),[0.5],1.25,0.75,3.45)
    W(((-5.0,9.5),(5.0,9.5)),[0.5],1.9,0,3.15,'door')
    sash(((-5.0,2.0),(-5.0,9.5)),[0.28,0.55,0.82],1.35,0.8,3.4)
    sash(((5.0,9.5),(5.0,2.0)),[0.28,0.55,0.82],1.35,0.8,3.4)
    # older section: multi-light storefront/warehouse openings, regular
    for seg in [((-5.0,-7.5),(-5.0,2.0)),((5.0,2.0),(5.0,-7.5))]:
        sash(seg,[0.2,0.5,0.8],1.45,0.85,3.1); sash(seg,[0.2,0.5,0.8],1.05,3.9,5.9)
    sash(((5.0,-7.5),(-5.0,-7.5)),[0.22,0.5,0.78],1.25,0.85,3.1)
    sash(((5.0,-7.5),(-5.0,-7.5)),[0.22,0.5,0.78],1.05,3.9,5.9)
    s.box(-3.2,3.2,1.55,2.35,3.35,3.55,mat='accent')  # shed awning over older-section door line
    # loading docks both sides, legible with dark dock doors
    for sgn in (1,-1):
        s.box(min(5.0*sgn,6.35*sgn),max(5.0*sgn,6.35*sgn),-6.6,-3.2,0,1.15,mat='trim')
        seg=((6.35*sgn,-6.4),(6.35*sgn,-3.4)) if sgn>0 else ((6.35*sgn,-3.4),(6.35*sgn,-6.4))
        W(seg,[0.5],2.2,1.15,3.6)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0/total 7.6 (parapet) from 2-story section+photo; Overture height 4.71 not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

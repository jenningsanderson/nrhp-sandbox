#!/usr/bin/env python3
"""Gassaway Depot (Between 4th and 5th Sts., Gassaway).
Evidence: B&O depot 78x35 ft rectangle, projecting pavilions centre of each long facade 26 ft long projecting 6 ft, 2-story, hip roof red ceramic French tile with cresting, pavilion gables raked parapets stone caps, 1st floor rusticated banded ashlar stone, 2nd red brick Flemish bond + brick band at sill level, 6/6 sash: pavilion bank of five, side wings 3 bays centre paired, ends 5 bays, large shallow arched entrance pavilion with paired doors+arched transom. Photo viewed front elevation.
MATCH: Top score 115 point-in-footprint name 'Gassaway Depot', 331.5 m2, 23.4x18.1 m frame vs 23.8x10.7+pavilions - converges. Accepted high confidence.
Frame u at 76 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="94000215"; NAME='Gassaway Depot'; GERS="27ddac3b-48cc-40c9-807f-a99adcbd1c7a"
ANG=76; EAVE=7.4; TOTAL=10.6
WALL=[0.47,0.25,0.19,1]; ROOF=[0.76,0.37,0.20,1]; ACCENT=[0.16,0.20,0.24,1]; TEXTURE='brick'  # roof=bright French tile vs dark brick (stage-5)
ANCHOR=(-80.77644603333333, 38.67118469166667)
FOOTPRINTS=[
 {'gersId': '27ddac3b-48cc-40c9-807f-a99adcbd1c7a', 'version': 1, 'outline': [[-80.7765268, 38.6711585], [-80.7765454, 38.6711013], [-80.7764123, 38.6710749], [-80.7763945, 38.6711295], [-80.7763593, 38.6711225], [-80.7763346, 38.6711987], [-80.7763672, 38.6712051], [-80.7763432, 38.6712789], [-80.7764752, 38.6713051], [-80.7764981, 38.6712346], [-80.7765354, 38.671242], [-80.7765604, 38.6711652], [-80.7765268, 38.6711585]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000ec9d769db23154c059f78f85e8554340fe367aebb23154c0cbe6bba5e6554340942d37bdb03154c04f5546c8e5554340d5928e72b03154c0bff04a92e755434082dceadeaf3154c00d8e9257e755434035705177af3154c011cfc8d6e9554340f96b0d00b03154c047b4780cea554340359e639baf3154c057ff8c77ec554340ec8909c5b13154c0aa115553ed554340fe391625b23154c0c978ef03eb554340eccb88c1b23154c0cfd90242eb5543409857642ab33154c04d1bc4bde8554340ec9d769db23154c059f78f85e8554340",-80.77644603333333,38.67118469166667)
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

    # stage-5: ashlar stone first storey wraps pavilions, raked parapets, paired doors/bays, no chimney
    s.walls(-11.9,11.9,-5.35,5.35,3.55,7.4)
    s.walls(-11.9,11.9,-5.35,5.35,0,3.55,mat='trim')  # rusticated ashlar first floor
    hip(-11.9,11.9,-5.35,5.35,7.4,9.8,inset=5.0)
    for sgn in (1,-1):
        v0,v1=min(5.35*sgn,7.2*sgn),max(5.35*sgn,7.2*sgn)
        s.walls(-4.0,4.0,v0,v1,0,3.55,mat='trim')  # ashlar wraps pavilion
        s.walls(-4.0,4.0,v0,v1,3.55,8.2)
        gable(-4.0,4.0,v0,v1,8.2,10.35,axis='v',over=0.16)
        # raked parapet with stone cap along front gable slopes
        vf=7.28*sgn
        for s2 in (1,-1):
            s.B.roof_quad('trim',(s.T(s2*4.05,vf),8.15),(s.T(s2*3.8,vf),8.15),(s.T(s2*0.12,vf),10.42),(s.T(-s2*0.12,vf),10.42))
        s.box(-0.35,0.35,vf-0.14,vf+0.14,10.35,10.58,mat='trim')
    for sgn in (1,-1):
        v=7.2*sgn; seg=((-4.0,v),(4.0,v)) if sgn>0 else ((4.0,v),(-4.0,v))
        sash(seg,[0.14,0.32,0.5,0.68,0.86],0.92,4.6,6.9)  # bank of five
        # paired doors under shallow arch with transom (not a dark disc)
        W(seg,[0.41,0.59],1.05,0.25,2.75,'door')
        W(seg,[0.5],2.5,2.82,3.5,'arch')
        for a,b in [((-11.9,5.35*sgn),(-4.0,5.35*sgn)),((4.0,5.35*sgn),(11.9,5.35*sgn))]:
            sg=(a,b) if sgn>0 else (b,a); L=7.9
            # three bays, centre paired explicitly
            sash(sg,[0.16,0.44,0.56,0.84],0.92,4.6,6.9)
            sash(sg,[0.2,0.5,0.8],0.92,1.05,3.05)
    for seg in [((-11.9,-5.35),(-11.9,5.35)),((11.9,5.35),(11.9,-5.35))]:
        sash(seg,[0.14,0.32,0.5,0.68,0.86],0.9,4.6,6.9)
        sash(seg,[0.22,0.5,0.78],0.92,1.05,3.05)
    s.band(-11.9,11.9,-5.35,5.35,4.32,4.58,mat='wall',off=0.1)  # brick sill band
    s.band(-11.9,11.9,-5.35,5.35,3.55,3.8,mat='trim',off=0.09)  # stone/brick string course
    s.band(-11.9,11.9,-5.35,5.35,7.05,7.4,mat='trim',off=0.09)
    # tile cresting + raised hip crests, no unevidenced chimney
    s.box(-7.0,7.0,-0.16,0.16,9.8,10.08,mat='roof')
    for u in (-6,-3,0,3,6): s.box(u-0.14,u+0.14,-0.14,0.14,10.08,10.34,mat='roof')
    for u in (-10.5,10.5): s.box(u-0.3,u+0.3,-0.3,0.3,8.6,9.0,mat='roof')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4/total 10.6 (pavilion gables) from 2 stories+hip; Overture height null.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

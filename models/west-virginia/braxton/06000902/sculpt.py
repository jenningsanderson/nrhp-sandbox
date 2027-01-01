#!/usr/bin/env python3
"""Smith, Michael, House (End of Cty Rte 5/11, 1 mi. from jct. Cty Rte. 19/26, Cedarville).
Evidence: Double-pen log house 40x19 ft, 6-ft porch across entire front; original 22x19 ft 1848 hand-hewn logs on rock pillars, clay chinking, later lap siding; 1878 log addition 18x19 ft west end, double stone fireplace between sections; tin roof (orig oak shingle), attic loft. Photos PDF not digitized (22 KB placeholder) - text-only.
MATCH: Top score 90 point-in-footprint, 177.9 m2, margin 68; 13.2x13.8 m frame vs 12.2x5.8 m house+porch: footprint oversize/square vs long rectangle, flagged provisional; modelled documented 40x19 ft plan centred in footprint.
Frame u at 138 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="06000902"; NAME='Smith, Michael, House'; GERS="30c6f281-188b-4e84-8411-8be4763341fc"
ANG=138; EAVE=3.1; TOTAL=5.6
WALL=[0.42,0.30,0.20,1]; ROOF=[0.34,0.36,0.38,1]; ACCENT=[0.74,0.65,0.52,1]; TEXTURE='clapboard'  # wall=log, accent=lap siding, glass=roof (stage-5)
ANCHOR=(-80.800981425, 38.81095525)
FOOTPRINTS=[
 {'gersId': '30c6f281-188b-4e84-8411-8be4763341fc', 'version': 1, 'outline': [[-80.8010903, 38.8109493], [-80.8009794, 38.8108702], [-80.8008725, 38.8109612], [-80.8009835, 38.8110403], [-80.8010903, 38.8109493]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000024e93f10453354c0671bc92fcd67434043f1193f433354c086263f98ca67434002f1ba7e413354c097299c93cd674340ae484c50433354c0781e262bd067434024e93f10453354c0671bc92fcd674340",-80.800981425,38.81095525)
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

    # stage-5: two pens differentiated at fireplace line, porch floor/steps/pillars, smaller eaves
    # original 1848 log pen (east, u -0.6..6.1) vs 1878 lap-sided addition (west, u -6.1..-0.6)
    s.walls(-0.6,6.1,-2.9,2.9,0.45,3.1,mat='wall')
    s.walls(-6.1,-0.6,-2.9,2.9,0.45,2.95,mat='accent')
    gable(-0.6,6.1,-2.9,2.9,3.1,5.6,axis='u',over=0.25)
    gable(-6.1,-0.6,-2.9,2.9,2.95,5.35,axis='u',over=0.25,gmat='accent')
    # clay chinking lines on log pen, lap-siding lines on addition (front/back)
    for h in (0.9,1.35,1.8,2.25,2.7):
        s.seg((-0.6,2.9),(6.1,2.9),h,h+0.07,mat='trim',off=0.04)
        s.seg((6.1,-2.9),(-0.6,-2.9),h,h+0.07,mat='trim',off=0.04)
        s.seg((-6.1,2.9),(-0.6,2.9),h,h+0.05,mat='wall',off=0.04)
    # seam/step at fireplace line
    s.box(-0.78,-0.42,2.82,3.02,0.45,3.1,mat='trim'); s.box(-0.78,-0.42,-3.02,-2.82,0.45,3.1,mat='trim')
    # rock pillars (visible, individual) under sills and porch
    for u in (-5.7,-3.4,-0.6,2.2,5.7):
        s.box(u-0.42,u+0.42,2.45,3.15,0,0.45,mat='trim'); s.box(u-0.42,u+0.42,-3.15,-2.45,0,0.45,mat='trim')
        s.box(u-0.42,u+0.42,4.05,4.65,0,0.4,mat='trim')
    s.box(-6.1,6.1,2.9,4.8,0.18,0.42,mat='trim')  # porch floor
    s.roof_shed_v(-6.1,6.1,2.9,4.85,2.9,2.58,over=0.18)  # 6-ft front porch roof, sloping
    for u in (-5.8,-2.9,0,2.9,5.8): s.column(u,4.55,0.42,2.62,r=0.09)
    s.steps(((-6.1,4.8),(6.1,4.8)),0.54,w=1.7,top=0.42,n=3)
    # openings: two windows per pen front, door in original pen; rear reduced to two (inferred)
    sash(((-6.1,2.9),(6.1,2.9)),[0.13,0.32,0.68,0.88],0.85,1.05,2.5,mat='roof')
    W(((-6.1,2.9),(6.1,2.9)),[0.54],1.0,0.42,2.45,'door')
    sash(((6.1,-2.9),(-6.1,-2.9)),[0.3,0.72],0.85,1.05,2.5,mat='roof')
    W(((-6.1,-2.9),(-6.1,2.9)),[0.5],0.75,3.45,4.4,mat='roof'); W(((6.1,2.9),(6.1,-2.9)),[0.5],0.75,3.6,4.55,mat='roof')
    s.chimney(-0.6,0,4.4,6.15,w=1.05,mat='trim')  # central double stone fireplace
    s.box(-1.25,0.05,-0.62,0.62,5.55,5.8,mat='trim')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.1/total 5.6 from 1.5-story log house+attic; Overture height null.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

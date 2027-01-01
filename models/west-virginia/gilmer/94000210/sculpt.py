#!/usr/bin/env python3
"""Cedarville School (Jct. of Smith Ave. and Edmond St., Cedarville).
Evidence: 1923 Craftsman school 2-story stucco (willow-wythe striated) on raised cut-sandstone basement 4 ft above grade, T-plan approx 50x80 ft, shallow hipped roofs (slate replaced tin), single hipped dormer south, banks of rolled steel windows, double front doors beneath 2-story arched pavilion, classrooms 12 ft ceilings, gym/auditorium. Photo viewed: stucco block, steel window banks, arched entry pavilion, hip roof.
MATCH: Top score 90 point-in-footprint, 390.8 m2, 22.7x18.5 m frame vs 24.4x15.2 m T-plan - converges. Accepted.
Frame u at 17 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="94000210"; NAME='Cedarville School'; GERS="ea375069-4675-448e-876e-921e6dee152d"
ANG=17; EAVE=8.2; TOTAL=10.4
WALL=[0.87,0.83,0.75,1]; ROOF=[0.36,0.37,0.38,1]; ACCENT=[0.66,0.55,0.41,1]; TEXTURE='stucco'  # accent=cut sandstone, glass=roof, plain striated stucco (stage-5)
ANCHOR=(-80.81865583333334, 38.8404815)
FOOTPRINTS=[
 {'gersId': 'ea375069-4675-448e-876e-921e6dee152d', 'version': 2, 'outline': [[-80.8188433, 38.8405217], [-80.8187817, 38.8403628], [-80.8185589, 38.8404151], [-80.8185923, 38.8405013], [-80.8185653, 38.8405077], [-80.8185935, 38.8405804], [-80.8188433, 38.8405217]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000001e83baed673454c0068a0e37966b43400d045ceb663454c033631b02916b43406256de44633454c044c8d4b8926b43407a50f5d0633454c06cdfed8b956b4340fd48b65f633454c0a2c49dc1956b4340f7cdfdd5633454c04dd47723986b43401e83baed673454c0068a0e37966b4340",-80.81865583333334,38.8404815)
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

    # stage-5: regular equal steel-sash banks, basement windows, no chimney, Craftsman brackets
    s.walls(-11.5,8.0,-8.5,6.5,0,1.25,mat='accent')  # cut-sandstone basement
    s.walls(8.0,11.0,-6.0,2.0,0,1.25,mat='accent')
    s.walls(-11.5,8.0,-8.5,6.5,1.25,8.2)
    hip(-11.5,8.0,-8.5,6.5,8.2,9.9,inset=6.2)
    s.walls(-4.5,1.0,6.5,9.4,1.25,8.6)  # arched entry pavilion, protruding (T leg)
    s.walls(-4.5,1.0,6.5,9.4,0,1.25,mat='accent')
    hip(-4.5,1.0,6.5,9.4,8.6,10.2,inset=2.1)
    s.walls(8.0,11.0,-6.0,2.0,1.25,7.4)  # gym wing, stepped down
    hip(8.0,11.0,-6.0,2.0,7.4,8.9,inset=2.4)
    def bank(seg,centres,h0,h1):
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        for c in centres:
            sash(seg,[c-1.05/L,c,c+1.05/L],0.92,h0,h1,mat='roof')
    for seg in [((-11.5,6.5),(-4.5,6.5)),((1.0,6.5),(8.0,6.5))]:
        bank(seg,[0.5],2.25,4.55); bank(seg,[0.5],5.45,7.75)
        sash(seg,[0.25,0.5,0.75],0.8,0.3,1.05,mat='roof')
    W(((-4.5,9.4),(1.0,9.4)),[0.5],2.1,1.25,4.2,'arch',mat='roof')
    W(((-4.5,9.4),(1.0,9.4)),[0.5],1.6,5.2,8.05,'arch',mat='roof')
    for seg in [((-11.5,-8.5),(-11.5,6.5)),((8.0,-8.5),(-11.5,-8.5))]:
        bank(seg,[0.25,0.55,0.85],2.25,4.55); bank(seg,[0.25,0.55,0.85],5.45,7.75)
        sash(seg,[0.18,0.4,0.62,0.84],0.8,0.3,1.05,mat='roof')
    bank(((11.0,-6.0),(11.0,2.0)),[0.5],2.4,6.3)
    s.dormer(-1.75,-8.5,'S',8.35,w=1.7,h=1.35)  # single south hipped dormer only
    # striated stucco lines + Craftsman eave brackets
    for h in (2.1,3.2,4.3,5.4,6.5,7.6):
        s.seg((-11.5,6.5),(8.0,6.5),h,h+0.05,mat='trim',off=0.03)
    s.band(-11.5,8.0,-8.5,6.5,1.25,1.52,mat='trim',off=0.08)
    s.band(-11.5,8.0,-8.5,6.5,7.82,8.2,mat='trim',off=0.12)
    s.brackets(((-11.5,6.62),(8.0,6.62)),7.82,n=14)
    s.brackets(((-11.62,-8.5),(-11.62,6.5)),7.82,n=10)
    s.steps(((-4.5,9.4),(1.0,9.4)),0.5,w=2.6,top=1.25,n=5)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2/total 10.4 from raised basement+2 tall stories+shallow hip; Overture height 7.35 close, not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

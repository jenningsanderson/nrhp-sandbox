#!/usr/bin/env python3
"""Old Sutton High School (N. Hill Rd, Sutton).
Evidence: Victorian red brick school 68 ft front x 64 ft sides, tall paired narrow openings between rock-face sandstone raised basement and truncated hip roof, steeply pitched wall dormers with quarterlight/semicircular lights + pressed-tin shingles, 3-story truncated entrance tower round-headed openings, corbelled brick/stone cornices, rock-face beltcourse/water table, 8 classrooms + 3rd-floor auditorium. Photo viewed: brick block, dormers, tower, covered front steps.
MATCH: FLAGGED MERGED: top score 36.9 dist 18.3 m, 1321.3 m2 named 'Sutton Elementary School', 72 m long vs documented 20.7x19.5 m historic block; NRHP point 16 m south of polygon. Modelled historic block only at southern end of footprint (y -45..-25), later elementary mass north not modelled. Anchor is merged vertex-mean.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="79002570"; NAME='Old Sutton High School'; GERS="7774bb9c-07b8-4a3b-ac51-8e4d23b47acb"
ANG=0; EAVE=10.5; TOTAL=14.5
WALL=[0.56,0.29,0.21,1]; ROOF=[0.44,0.43,0.42,1]; ACCENT=[0.68,0.57,0.43,1]; TEXTURE='brick'  # accent=rock-face sandstone, glass=roof (stage-5)
ANCHOR=(-80.70736946428572, 38.66740394285715)
FOOTPRINTS=[
 {'gersId': '7774bb9c-07b8-4a3b-ac51-8e4d23b47acb', 'version': 2, 'outline': [[-80.7074699, 38.6672638], [-80.7074668, 38.6669925], [-80.707254, 38.666994], [-80.7072596, 38.6674859], [-80.7072074, 38.6674862], [-80.7072092, 38.6676492], [-80.7073378, 38.6676483], [-80.7073375, 38.6676231], [-80.7074468, 38.6676224], [-80.7074454, 38.6674977], [-80.7074739, 38.6674975], [-80.7074718, 38.6673149], [-80.7073965, 38.6673154], [-80.7073959, 38.6672643], [-80.7074699, 38.6672638]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000e2d9d42f472d54c0006773e6685543405f40d422472d54c0b1169f0260554340c6fd47a6432d54c06a50340f605543400df2c4bd432d54c044858f2d705543404f9fd3e2422d54c002c41330705543408a5b60ea422d54c0ac996b8775554340608ec305452d54c071ddde7f75554340006f8104452d54c0ee467aac745543403b6af1ce462d54c0dc099ba674554340292d12c9462d54c0ded38b907055434082d19b40472d54c0b554de8e70554340e7f5cc37472d54c017d11b936a5543408333f8fb452d54c0ff8e4d976a554340c4f473f9452d54c0e824a5ea68554340e2d9d42f472d54c0006773e668554340",-80.70736946428572,38.66740394285715)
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

    # stage-5: paired tall openings, stone basement walls (not cream wedge), dormer lights, covered steps
    # historic block only, southern sub-volume of merged footprint; centre v=-35.25, anchor offset ~35 m N
    s.walls(-8.5,10.0,-45.5,-25.0,0,1.6,mat='accent')  # rock-face sandstone raised basement
    s.walls(-8.5,10.0,-45.5,-25.0,1.6,10.5)
    hip(-8.5,10.0,-45.5,-25.0,10.5,13.5,inset=6.0)
    s.box(-4.5,6.0,-39.5,-31.0,13.48,13.66,mat='roof')
    s.walls(-1.8,3.3,-47.3,-45.5,0,12.6)
    hip(-1.8,3.3,-47.3,-45.5,12.6,14.5,inset=1.5)
    def paired(seg,ts,h0,h1,w=0.58):
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        for t in ts:
            sash(seg,[t-0.42/L,t+0.42/L],w,h0,h1,mat='roof')
    for seg in [((-8.5,-45.5),(-1.8,-45.5)),((3.3,-45.5),(10.0,-45.5))]:
        paired(seg,[0.3,0.72],2.6,5.6); paired(seg,[0.3,0.72],6.6,9.6); paired(seg,[0.3,0.72],0.35,1.35,w=0.5)
    W(((-1.8,-47.3),(3.3,-47.3)),[0.5],1.7,0.2,3.6,'arch',mat='roof')
    W(((-1.8,-47.3),(3.3,-47.3)),[0.5],1.25,4.6,7.4,'arch',mat='roof')
    W(((-1.8,-47.3),(3.3,-47.3)),[0.5],1.25,8.4,11.2,'arch',mat='roof')
    for seg in [((-8.5,-25.0),(-8.5,-45.5)),((10.0,-45.5),(10.0,-25.0)),((10.0,-25.0),(-8.5,-25.0))]:
        paired(seg,[0.18,0.4,0.62,0.84],2.6,5.6); paired(seg,[0.18,0.4,0.62,0.84],6.6,9.6)
        paired(seg,[0.18,0.4,0.62,0.84],0.35,1.35,w=0.5)
    for (u,v,f) in [(-5.5,-45.5,'S'),(6.8,-45.5,'S'),(-8.5,-35,'W'),(10.0,-35,'E'),(0.7,-25.0,'N')]:
        s.dormer(u,v,f,10.55,w=2.0,h=2.1)
        seg=((u-1.0,v),(u+1.0,v)) if f in 'SN' else ((u,v-1.0),(u,v+1.0))
        W(seg,[0.5],0.85,12.35,13.15,'disc',mat='roof')  # quarterlight/semicircular dormer light
    s.band(-8.5,10.0,-45.5,-25.0,1.6,1.92,mat='trim',off=0.09)
    s.band(-8.5,10.0,-45.5,-25.0,6.05,6.32,mat='accent',off=0.07)
    s.band(-8.5,10.0,-45.5,-25.0,10.05,10.5,mat='trim',off=0.1)
    s.band(-1.8,3.3,-47.3,-45.5,7.9,8.18,mat='accent',off=0.09)
    s.chimney(-7.6,-35,11.4,14.1,w=0.8,mat='wall'); s.chimney(9.1,-35,11.4,14.1,w=0.8,mat='wall')
    # covered entrance steps
    s.box(-1.6,3.1,-49.6,-47.3,3.85,4.05,mat='roof')
    for u in (-1.3,2.8): s.column(u,-49.3,0.5,3.85,r=0.13)
    s.steps(((-1.8,-47.3),(3.3,-47.3)),0.5,w=2.6,top=0.5,n=4)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.5/total 14.5 (tower/dormers) from raised basement+2 floors+auditorium roof; Overture height 5.07 not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

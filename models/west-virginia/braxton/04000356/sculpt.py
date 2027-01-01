#!/usr/bin/env python3
"""Haymond, William Edgar, House (110 S. Stonewall St., Sutton).
Evidence: 1894 Queen Anne (Franzheim), 2.5 stories, 4 bays, sandstone foundation, wood frame/coved siding under aluminium, slate hipped roof, octagonal 3-story NE tower flat roof with round-headed 3rd-floor windows, wide front porch flat roof on 4 round Doric columns, centred entrance+transom, pedimented front gable pair of bays with ox-eye, dentils, dormers E/S/W, red brick corbelled chimneys, rear shed porch on 5 turned posts. Photo p5 viewed: white house, porch columns, tower left, front gable right.
MATCH: FLAGGED MERGED: top candidate score 90 point-in-footprint but 829.3 m2 named 'R&W Electric', 57 m long L-polygon vs 4-bay house; footprint merges house with neighbouring/commercial mass to south. Modelled house only in northern portion of footprint (u 2..24 in frame), southern merged mass not modelled; anchor is merged-footprint vertex-mean so judge must check placement. Do not force whole polygon.
Frame u at 78 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="04000356"; NAME='Haymond, William Edgar, House'; GERS="129cbfb9-9e87-4a0e-851b-5a6e904d1019"
ANG=78; EAVE=7.6; TOTAL=10.8
WALL=[0.94,0.92,0.87,1]; ROOF=[0.30,0.32,0.36,1]; ACCENT=[0.58,0.27,0.20,1]; TEXTURE='clapboard'  # accent=brick chimneys/door, glass=roof slate (stage-5)
ANCHOR=(-80.70901466153845, 38.664304699999995)
FOOTPRINTS=[
 {'gersId': '129cbfb9-9e87-4a0e-851b-5a6e904d1019', 'version': 2, 'outline': [[-80.7088764, 38.664501], [-80.7091473, 38.6645511], [-80.7091765, 38.664449], [-80.7092208, 38.6642936], [-80.7090303, 38.6642656], [-80.7090832, 38.6640417], [-80.7090372, 38.6640346], [-80.709002, 38.6641741], [-80.7089806, 38.6642587], [-80.7089411, 38.6642542], [-80.7089214, 38.6642519], [-80.7088942, 38.6644023], [-80.7088796, 38.6644833], [-80.7088764, 38.664501]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000e000000ffb91e3b5e2d54c06494675e0e554340fd625bab622d54c0aa82ac0210554340dfa5d425632d54c0116e32aa0c5543402669a3df632d54c097789b9207554340e0979fc0602d54c0cdedb9a7065543402789809e612d54c012578451ff5443406f6990dd602d54c0cb34f515ff5443401cb3ec49602d54c0d42c2ba803554340e79f2af05f2d54c0af4ad86d0655434094d27d4a5f2d54c0869d184806554340cf1bddf75e2d54c02667cd3406554340be54c7855e2d54c08ff172220b5543404db38a485e2d54c07c1eedc90d554340ffb91e3b5e2d54c06494675e0e554340",-80.70901466153845,38.664304699999995)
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

    # stage-5: solid stacked octagon tower, reduced 12x12 m block, unclipped regular bays
    s.walls(3.7,16.3,-6.3,6.3,0,0.7,mat='trim')  # sandstone foundation
    s.band(3.7,16.3,-6.3,6.3,0.55,0.72,mat='accent',off=0.05)
    s.walls(4.0,16.0,-6.0,6.0,0.7,7.6)
    hip(4.0,16.0,-6.0,6.0,7.6,10.1,inset=4.2)
    s.walls(13.2,16.0,-6.0,-1.2,0.7,8.4)  # pedimented front-gable bay pair
    gable(13.2,16.0,-6.0,-1.2,8.4,10.3,axis='u',over=0.22)
    # solid octagonal tower: stacked prism bands (panelized, fills in render)
    tc=(15.0,4.9); tr=2.35
    tpts=[(tc[0]+tr*math.cos(math.radians(22.5+45*k)),tc[1]+tr*math.sin(math.radians(22.5+45*k))) for k in range(8)]
    for h0,h1 in [(0.7,3.6),(3.6,6.9),(6.9,9.9)]:
        s.prism(tpts,h0,h1,mat='trim')
    s.prism([(tc[0]+(tr+0.22)*math.cos(math.radians(22.5+45*k)),tc[1]+(tr+0.22)*math.sin(math.radians(22.5+45*k))) for k in range(8)],9.9,10.18,mat='roof',cap='roof')
    s.prism([(tc[0]+(tr+0.1)*math.cos(math.radians(22.5+45*k)),tc[1]+(tr+0.1)*math.sin(math.radians(22.5+45*k))) for k in range(8)],3.5,3.72,mat='accent')
    s.prism([(tc[0]+(tr+0.1)*math.cos(math.radians(22.5+45*k)),tc[1]+(tr+0.1)*math.sin(math.radians(22.5+45*k))) for k in range(8)],6.8,7.02,mat='accent')
    s.box(16.0,18.9,-6.3,3.9,3.5,3.72,mat='roof')  # front porch roof
    s.box(16.0,18.9,-6.3,3.9,0,0.55,mat='trim')  # porch floor
    s.seg((18.9,-6.3),(18.9,3.9),3.18,3.5,mat='trim',off=0.04)  # porch entablature
    s.box(1.8,4.0,-5.6,5.6,2.85,3.05,mat='roof')  # rear shed porch
    # openings: front 4-bay rhythm, door centred, sash split upper/lower
    for v in (-4.8,-2.4,2.7):
        sash(((16.0,v-1.0),(16.0,v+1.0)),[0.5],0.95,1.15,3.25,mat='roof')
        sash(((16.0,v-1.0),(16.0,v+1.0)),[0.5],0.95,4.5,6.75,mat='roof')
    W(((16.0,-0.9),(16.0,0.9)),[0.5],1.25,0.55,3.15,'door')
    W(((16.0,-6.0),(16.0,-1.2)),[0.5],0.8,8.75,9.55,'disc',mat='roof')  # ox-eye
    # tower windows on octagon faces (front, diagonal, side) each floor
    for k in range(8):
        seg=(tpts[k],tpts[(k+1)%8])
        sash(seg,[0.5],0.75,1.3,3.2,mat='roof'); sash(seg,[0.5],0.75,4.6,6.6,mat='roof')
        W(seg,[0.5],0.75,7.7,9.5,'arch',mat='roof')
    for seg in [((4.0,-6.0),(16.0,-6.0)),((16.0,6.0),(4.0,6.0)),((4.0,6.0),(4.0,-6.0))]:
        sash(seg,[0.22,0.5,0.78],0.95,1.15,3.25,mat='roof')
        sash(seg,[0.22,0.5,0.78],0.95,4.5,6.75,mat='roof')
    s.dormer(10.0,-6.0,'S',7.85,w=1.2,h=1.35); s.dormer(10.0,6.0,'N',7.85,w=1.2,h=1.35); s.dormer(4.0,0,'W',7.85,w=1.2,h=1.35)
    for v in (-5.9,-2.6,0.7,3.6): s.column(18.55,v,0.55,3.5,r=0.16)
    for v in (-5,-2.5,0,2.5,5): s.column(2.1,v,0,2.85,r=0.09)
    s.band(4.0,16.0,-6.0,6.0,7.22,7.6,mat='trim',off=0.08)
    s.brackets(((16.08,-6.0),(16.08,3.9)),7.22,n=10)
    for (u,v) in [(6.5,4.2),(6.5,-4.2)]:
        s.chimney(u,v,8.9,11.0,w=0.75,mat='accent'); s.box(u-0.5,u+0.5,v-0.5,v+0.5,10.55,10.78,mat='accent')
    s.steps(((16.0,-0.9),(16.0,0.9)),0.5,w=1.8,top=0.55,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6/total 10.8 (tower) from 2.5 stories+photo; Overture height null.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Nicholas County High School (Main St., Summerville).
Evidence: Renaissance Revival school 1913 'Old Main', two-story coursed rusticated sandstone with raised basement, T plan c.125x43 ft, flanking front projections with triangular pediments, recessed entrance with arched pediment and crenelated one-story bay, paired multi-pane doors/transoms, paired 2/2 windows, smooth belt courses, side pedimented parapets and projecting entrance bays, rear auditorium with stone buttresses, narrow windows and attic windows. Photo: rusticated stone front, pedimented end projection, paired tall windows, belt courses.
MATCH: Dist 15.0 m, name-sim 0.59 'Nicholas County Board of Education' (reuse), score 39.8, 930.2 m2 T footprint; accepted on name+form convergence.
Frame u at 117 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89000185"; NAME='Nicholas County High School'; GERS="bef1986e-87c1-4c61-806e-6ea6275f5c51"
ANG=117; EAVE=10.4; TOTAL=13.4
WALL=[0.64, 0.56, 0.46, 1]; ROOF=[0.58, 0.55, 0.50, 1]; ACCENT=[0.17, 0.2, 0.23, 1]; TEXTURE="ashlar"
ANCHOR=(-80.857671425, 38.2808673375)
FOOTPRINTS=[
 {'gersId': 'bef1986e-87c1-4c61-806e-6ea6275f5c51', 'version': 2, 'outline': [[-80.8576986, 38.2809443], [-80.8579052, 38.2808628], [-80.8578155, 38.2807226], [-80.8576218, 38.2807991], [-80.8575662, 38.2807122], [-80.8574043, 38.280776], [-80.8576054, 38.2810902], [-80.8577544, 38.2810315], [-80.8576986, 38.2809443]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000cd34ab88e43654c0b23f9afbf5234340604436ebe73654c0dd54ee4ff32343401fa0fb72e63654c0c11fd9b7ee2343408cd58b46e33654c0859f9339f1234340ebc9575de23654c04b4b9b60ee234340c9fc48b6df3654c038c0cc77f0234340df77c201e33654c0f11c80c3fa2343400200b672e53654c0aad216d7f8234340cd34ab88e43654c0b23f9afbf5234340",-80.857671425,38.2808673375)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # Stage-5: pediments rebuilt as masonry front-projection gables,
    # arched pediment + crenellation + stepped surround on entrance bay,
    # roofs lightened and set back behind parapets, side entrance bays
    # with pedimented parapets, buttresses along auditorium sides.
    s.box(-19.5,19.5,-16.3,-0.7,0,1.3,mat='trim'); s.box(-8.7,8.8,-0.7,18.5,0,1.3,mat='trim')
    s.walls(-19.5,19.5,-16.3,-0.7,1.3,10.4)
    # Stage-6: tall masonry parapet + deep cornice hide a low, pale,
    # well-set-back roof (photo read), instead of a dominant dark hip.
    # Stage-7: NO hip roofs at all (photo: roof invisible behind deep
    # cornice/parapet). Flat decks inset 1.4 m and ~1 m below parapet
    # top, framed by a thick stone parapet rim cap.
    s.band(-19.5,19.5,-16.3,-0.7,10.4,11.55,mat='wall',off=0.22)
    s.band(-19.5,19.5,-16.3,-0.7,11.05,11.55,mat='trim',off=0.40)
    s.walls(-18.9,18.9,-15.7,-1.3,10.5,11.55)  # inner parapet face
    for a,b,c,d in ((-19.7,19.7,-16.55,-15.85),( -19.7,19.7,-1.15,-0.45),(-19.7,-19.0,-16.55,-0.45),(19.0,19.7,-16.55,-0.45)):
        s.box(a,b,c,d,11.55,11.75,mat='trim')  # parapet rim cap
    s.box(-18.9,18.9,-15.7,-1.3,10.4,10.58,mat='wall')  # stone terrace inside parapet
    s.box(-16.5,16.5,-13.3,-3.7,10.58,10.72,mat='roof')  # small inset flat deck
    s.walls(-8.7,8.8,-0.7,18.5,1.3,9.6)
    s.band(-8.7,8.8,-0.7,18.5,9.6,10.65,mat='wall',off=0.22)
    s.band(-8.7,8.8,-0.7,18.5,10.25,10.65,mat='trim',off=0.40)
    s.walls(-8.1,8.2,-0.1,17.9,9.7,10.65)
    for a,b,c,d in ((-8.9,9.0,-0.95,-0.25),(-8.9,9.0,18.25,18.95),(-8.9,-8.2,-0.95,18.95),(8.3,9.0,-0.95,18.95)):
        s.box(a,b,c,d,10.65,10.85,mat='trim')
    s.box(-8.1,8.2,-0.1,17.9,9.6,9.78,mat='wall')
    s.box(-5.7,5.8,2.3,15.5,9.78,9.92,mat='roof')  # small inset flat deck
    # flanking front projections (full-height masonry) + pediment gables
    for u0,u1 in ((-19.5,-12.0),(12.0,19.5)):
        # Stage-7: wider (7.5 m), deeper (2.4 m proud) full-height masonry
        # projections; pediment 3.0 m rise with stepped stone coping.
        s.walls(u0,u1,-18.7,-16.3,1.3,10.4)
        s.roof_gable(u0,u1,-18.7,-15.0,10.4,13.4,axis='v',over=0.28,gable='wall',mat='wall')  # masonry pediment prism
        s.band(u0,u1,-18.7,-16.3,9.95,10.55,mat='trim',off=0.38)
        for uu in (u0+0.45,u1-0.45): s.box(uu-0.42,uu+0.42,-19.0,-18.55,1.3,9.95,mat='trim')
        um=(u0+u1)/2
        for i in range(7):  # coping steps up both pediment slopes
            f=i/6; uu=u0+0.3+(um-u0-0.3)*f; hh=10.55+2.75*f
            s.box(uu-0.55,uu+0.55,-19.05,-18.45,hh,hh+0.32,mat='trim')
            uu2=u1-0.3-(u1-um-0.3)*f
            s.box(uu2-0.55,uu2+0.55,-19.05,-18.45,hh,hh+0.32,mat='trim')
        W(((u0,-18.78),(u1,-18.78)),[0.5],1.5,10.85,12.5,'arch')  # tympanum window
    # pedimented parapets on both end (side) elevations, per text/photo
    for uu in (-19.62,19.62):
        s.B.g.triangle('wall',P(s.T(uu,-15.6),11.55),P(s.T(uu,-1.4),11.55),P(s.T(uu,-8.5),13.15))
        for i in range(7):
            f=i/6; vv=-15.3+6.8*f; hh=11.6+1.45*f
            s.box(uu-0.3,uu+0.3,vv-0.55,vv+0.55,hh,hh+0.3,mat='trim')
            vv2=-1.7-6.8*f
            s.box(uu-0.3,uu+0.3,vv2-0.55,vv2+0.55,hh,hh+0.3,mat='trim')
    # entrance bay with crenellation, arched pediment, stepped surround
    # Stage-6: entrance bay enlarged to a masonry identity feature
    # Stage-7: entrance bay 8.4 m wide, 3.0 m proud, merlons 0.85x0.95 m;
    # arched pediment on facade above bay, 7.4 m wide rising to 9.9 m.
    s.box(-4.2,4.2,-19.3,-16.3,1.3,6.6,mat='wall'); s.box(-4.55,4.55,-19.65,-16.0,6.6,7.05,mat='trim')
    for u in (-3.85,-2.55,-1.28,0.0,1.28,2.55,3.85): s.box(u-0.43,u+0.43,-19.7,-19.05,7.05,8.0,mat='wall')
    for v in (-18.6,-17.5,-16.4):
        s.box(-4.6,-3.95,v-0.43,v+0.43,7.05,8.0,mat='wall'); s.box(3.95,4.6,v-0.43,v+0.43,7.05,8.0,mat='wall')
    s.roof_gable(-3.7,3.7,-17.7,-16.1,7.3,9.9,axis='v',over=0.22,gable='wall',mat='wall')  # arched pediment
    for i in range(6):
        f=i/5; hh=7.45+2.25*f
        s.box(-3.55+3.55*f-0.5,-3.55+3.55*f+0.5,-18.0,-17.45,hh,hh+0.3,mat='trim')
        s.box(3.55-3.55*f-0.5,3.55-3.55*f+0.5,-18.0,-17.45,hh,hh+0.3,mat='trim')
    W(((-3.7,-17.78),(3.7,-17.78)),[0.5],1.7,7.7,9.3,'arch')
    W(((-4.2,-19.3),(4.2,-19.3)),[0.5],2.9,1.3,5.2,'door')
    W(((-4.2,-19.3),(4.2,-19.3)),[0.5],2.5,5.3,6.4,'arch')  # arched transom
    for i,du in enumerate((1.85,2.3,2.75,3.2,3.65)):  # stepped surround
        for sgn in (-1,1): s.box(sgn*du-0.24,sgn*du+0.24,-19.62,-19.2,1.3,6.6-i*0.55,mat='trim')
    W(((-19.5,-18.75),(19.5,-18.75)),[0.075,0.12,0.88,0.925],0.9,2.2,5.4); W(((-19.5,-18.75),(19.5,-18.75)),[0.075,0.12,0.88,0.925],0.9,6.4,9.6)
    W(((-13.5,-16.3),(13.5,-16.3)),[0.14,0.26,0.74,0.86],0.85,2.2,5.4); W(((-13.5,-16.3),(13.5,-16.3)),[0.14,0.26,0.74,0.86],0.85,6.4,9.6)
    # side entrance bays + pedimented parapets
    for sgn in (-1,1):
        ua,ub=(19.5,20.6) if sgn>0 else (-20.6,-19.5)
        s.walls(ua,ub,-10.6,-6.4,1.3,5.8); s.box(ua-0.15,ub+0.15,-10.8,-6.2,5.8,6.15,mat='trim')
        s.roof_gable(ua,ub,-10.6,-6.4,6.15,7.2,axis='u',over=0.12)
        W(((ub if sgn>0 else ua,-10.6),(ub if sgn>0 else ua,-6.4)),[0.5],1.3,1.3,4.6,'door')
    W(((19.5,-16.3),(19.5,-0.7)),[0.18,0.82],0.95,2.2,5.4); W(((19.5,-16.3),(19.5,-0.7)),[0.3,0.7],0.9,6.4,9.6)
    W(((-19.5,-0.7),(-19.5,-16.3)),[0.18,0.82],0.95,2.2,5.4); W(((-19.5,-0.7),(-19.5,-16.3)),[0.3,0.7],0.9,6.4,9.6)
    W(((-8.7,18.5),(8.8,18.5)),[0.25,0.5,0.75],0.85,3.0,7.8,'arch'); W(((-8.7,18.5),(8.8,18.5)),[0.25,0.5,0.75],0.7,8.4,9.4)
    W(((8.8,-0.7),(8.8,18.5)),[0.25,0.5,0.75],0.8,3.0,7.8,'arch'); W(((-8.7,18.5),(-8.7,-0.7)),[0.25,0.5,0.75],0.8,3.0,7.8,'arch')
    W(((8.8,-0.7),(8.8,18.5)),[0.25,0.5,0.75],0.65,8.4,9.4); W(((-8.7,18.5),(-8.7,-0.7)),[0.25,0.5,0.75],0.65,8.4,9.4)
    for h in (5.8,10.0): s.band(-19.5,19.5,-16.3,-0.7,h,h+0.35,mat='trim',off=0.09)
    s.band(-8.7,8.8,-0.7,18.5,5.8,6.15,mat='trim',off=0.09)
    for u in (-7.5,-2.5,2.5,7.5): s.box(u-0.45,u+0.45,18.5,19.15,1.3,9.6,mat='wall')
    for v in (1.5,6.5,11.5,16.5):  # buttresses along auditorium sides
        s.box(8.8,9.5,v-0.45,v+0.45,1.3,9.6,mat='wall'); s.box(-9.4,-8.7,v-0.45,v+0.45,1.3,9.6,mat='wall')
    s.steps(((-4.2,-19.3),(4.2,-19.3)),0.5,w=5.2,top=1.3,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.4 m / total 11.6 m from nomination description + photo proportion; Overture height 8.237046241760254 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

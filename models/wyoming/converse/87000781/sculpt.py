#!/usr/bin/env python3
"""US Post Office--Douglas Main, 129 N. Third St., Douglas (87000781).
Evidence read/seen: NPS nomination Section 7 + Photos (digitized Text+Photos,
fetched to shared Wyoming NPS cache 2026-12-30; photos viewed as contact sheet).
1916 two-story red brick post office on raised basement, symmetrical 5-bay west front, semicircular arched 1st-floor bays with fan windows, flat-arched 2nd-floor windows, copper-clad hipped roof with projecting eaves, fine brick banding, 1950s 1-story rear (east) addition with tar roof. Point-in-footprint, Overture-named United States Post Office.
Local frame u east / v north (angle 0 deg); origin = footprint ring
vertex-mean, never the NRHP point. No arguments; writes candidate.gltf beside
itself. No generic generator, no photo textures. HELD at stage 3 (mean 3.4); stage 5 fix PENDING-REJUDGE."""
FOOTPRINTS=[
 {'gersId': '196a4080-52c3-4c1e-a30a-afad9ac58804', 'version': 3, 'outline': [[-105.383513, 42.7606701], [-105.3836086, 42.7606707], [-105.3836078, 42.7607341], [-105.3837336, 42.7607349], [-105.3837335, 42.7607506], [-105.3839086, 42.7607518], [-105.3839107, 42.7605767], [-105.3837356, 42.7605755], [-105.3837354, 42.7605951], [-105.3837184, 42.760595], [-105.3837186, 42.7605781], [-105.3836243, 42.7605775], [-105.3836241, 42.7605943], [-105.3836095, 42.7605942], [-105.3836091, 42.7606286], [-105.3835135, 42.760628], [-105.383513, 42.7606701]]},
]
import math, sys
from pathlib import Path
REF="87000781"; NAME="US Post Office--Douglas Main"
GERS="196a4080-52c3-4c1e-a30a-afad9ac58804"
ANG=0; EAVE=8.3; TOTAL=10.7
WALL=[0.52, 0.3, 0.23, 1]; ROOF=[0.21, 0.35, 0.32, 1]; ACCENT=[0.34, 0.41, 0.45, 1]; TEXTURE="brick"
ANCHOR=(-105.3836815,42.760641)
WKB="01030000000100000011000000d0251c7a8b585ac0c44549a35d614540b8dd150b8d585ac041c351a85d61454064dfba078d585ac0db3928bc5f61454016985f178f585ac08236dec25f6145404c38f4168f585ac0c9b4914660614540cd6960f591585ac0c3afa2506061454068452ffe91585ac0c04cca935a614540e613c31f8f585ac0c651b9895a6145405254ec1e8f585ac0baff232e5b614540e7b79ed78e585ac025404d2d5b6145407b7775d88e585ac0e3c6889f5a614540db9cef4c8d585ac06649809a5a61454047dd184c8d585ac013036e275b614540d63bdc0e8d585ac07e4397265b614540acbc2e0d8d585ac07db328475c614540c504357c8b585ac0003620425c614540d0251c7a8b585ac0c44549a35d614540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# footprint bounds in local u/v (m about anchor): u -18.73..13.77, v -7.23..12.25
U0,U1,V0,V1=-18.73,13.77,-7.23,12.25
X0,X1,Y0,Y1=U0,U1,V0,V1
OUTLINE_UV=[(13.77, 3.22), (5.96, 3.29), (6.03, 10.3), (-4.26, 10.39), (-4.25, 12.12), (-18.56, 12.25), (-18.73, -7.1), (-4.42, -7.23), (-4.4, -5.07), (-3.01, -5.08), (-3.03, -6.95), (4.68, -7.01), (4.69, -5.16), (5.89, -5.17), (5.92, -1.37), (13.73, -1.43)]

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 5 (HELD stage-3 mean 3.4, footprintProblem none): signature
    # fenestration first -- broad semicircular arches with pale 8-light
    # fanlights, diamond-inset inter-floor band, deeper bracketed eaves,
    # darker copper, detailed rear wing + loading platform (Section 7).
    MX1=X0+14.5  # main block east wall
    def fan(seg,t,w,yc):
        # Pale semicircular fanlight with radial division over an arch bay.
        a,b=s.T(*seg[0]),s.T(*seg[1])
        o=[(0.5*math.cos(math.pi*i/10),yc+(w/2)*math.sin(math.pi*i/10)) for i in range(11)]
        s.B.poly(a,b,t,w,o,"trim",0.115)
        for ang in (30,60,90,120,150):
            r=math.radians(ang); ex,ey=0.48*math.cos(r),yc+(w/2-0.04)*math.sin(r)
            s.B.poly(a,b,t,w,[(-0.018,yc),(0.018,yc),(ex+0.018,ey),(ex-0.018,ey)],"accent",0.13)
        s.B.poly(a,b,t,w,[(-0.5,yc-0.045),(0.5,yc-0.045),(0.5,yc+0.045),(-0.5,yc+0.045)],"accent",0.13)
    def archbay(seg,t,w=2.05):
        s.win(seg,t,w,1.65,5.05,"arch")
        fan(seg,t,w-0.25,5.05-(w-0.25)/2)
    def diamonds(seg,n,yc=5.52):
        a,b=s.T(*seg[0]),s.T(*seg[1])
        for i in range(n):
            tt=(i+0.5)/n
            s.B.poly(a,b,tt,0.42,[(0,yc-0.21),(0.5,yc),(0,yc+0.21),(-0.5,yc)],"accent",0.14)
    # Massing: raised basement + main block, steeper copper hip, deep eaves.
    s.walls(X0,MX1,Y0,Y1,0,1.25)
    s.walls(X0,MX1,Y0,Y1,1.25,8.3)
    s.roof_hip(X0,MX1,Y0,Y1,8.3,10.6,5.0,over=1.0)
    # Rear (east) one-story wing inside the footprint's middle block,
    # parapet + sandstone coping, tar roof inset.
    RX1=5.92
    s.walls(MX1,RX1,-5.2,10.3,0,5.35)
    s.box(MX1-0.1,RX1-0.25,-4.95,10.05,5.35,5.5,"accent")  # tar roof
    for u0,u1,v0,v1 in ((MX1,RX1,10.02,10.38),(MX1,RX1,-5.48,-5.12),
                        (RX1-0.16,RX1+0.12,-5.2,10.3)):
        s.box(u0,u1,v0,v1,5.35,5.72,"trim")  # parapet coping rim
    # Loading platform east of the wing (footprint east strip): concrete
    # platform, brick N/E walls, overhead door east, open south marquee.
    s.box(RX1,X1,-1.43,3.22,0,1.25,"trim")
    s.walls(RX1,X1,-1.43,3.22,1.25,3.55,sides="NE")
    s.box(RX1-0.15,X1+0.35,-1.75,3.55,3.55,3.78,"accent")  # flat metal roof
    for u in (RX1+2.0,RX1+4.6,X1-0.5):
        s.column(u,-1.55,1.25,3.55,r=0.12)
    s.win(((X1,-1.43),(X1,3.22)),0.5,2.6,1.25,3.35,"rect")  # overhead door
    # West front: five broad arched bays, entry centre, fanlights.
    for t in (0.12,0.31,0.69,0.88):
        archbay(((X0,Y1),(X0,Y0)),t)
    archbay(((X0,Y1),(X0,Y0)),0.5,2.15)
    s.win(((X0-0.12,Y1),(X0-0.12,Y0)),0.5,1.6,1.25,3.75,"door")
    # Second-floor flat-arched windows aligned over the arches, enlarged.
    for t in (0.12,0.31,0.5,0.69,0.88):
        s.win(((X0,Y1),(X0,Y0)),t,1.55,5.95,7.85,"rect")
    # Side facades: three arched bays + aligned second-floor windows.
    for seg in (((MX1,Y1),(X0,Y1)),((X0,Y0),(MX1,Y0))):
        for t in (0.22,0.5,0.78):
            archbay(seg,t,1.9)
            s.win(seg,t,1.45,5.95,7.85,"rect")
    # Rear wing: three arched bays on N and S facades, one each side of
    # the loading platform on the east facade (Section 7).
    for t in (0.22,0.5,0.78):
        archbay(((RX1,10.3),(MX1,10.3)),t,1.85)
        archbay(((MX1,-5.2),(RX1,-5.2)),t,1.85)
    archbay(((RX1,3.4),(RX1,10.1)),0.5,1.85)
    archbay(((RX1,-5.0),(RX1,-1.6)),0.5,1.85)
    # Broad granite stair with stepped cheek walls and rails.
    s.steps(((X0,Y1),(X0,Y0)),0.5,w=4.6,top=1.25,n=6)
    cy=(Y0+Y1)/2
    for dv in (-2.55,2.55):
        for i in range(4):
            s.box(X0-2.3+i*0.55,X0-1.75+i*0.55,cy+dv-0.22,cy+dv+0.22,0,0.45+i*0.3,"trim")
        s.box(X0-2.35,X0-0.1,cy+dv-0.07,cy+dv+0.07,1.55,1.68,"accent")
    for t in (0.18,0.38,0.62,0.82):
        s.win(((X0,Y1),(X0,Y0)),t,1.1,0.32,1.02,"rect")  # basement windows
    # Louvered roof vent seated into the east slope (photo), brick + cap.
    s.box(-7.3,-6.1,7.6,8.8,8.7,10.55,"wall")
    s.box(-6.18,-6.02,7.85,8.55,9.5,10.25,"accent")
    s.box(-7.45,-5.95,7.45,8.95,10.55,10.72,"trim")
    # Decorative bands: diamond-inset inter-floor band, granite water
    # table, deep eave cornice with scrolled brackets (Section 7).
    s.band(X0,MX1,Y0,Y1,5.32,5.78,mat="trim",off=0.11)
    diamonds(((X0,Y1),(X0,Y0)),9)
    diamonds(((MX1,Y1),(X0,Y1)),7)
    diamonds(((X0,Y0),(MX1,Y0)),7)
    s.band(X0,MX1,Y0,Y1,1.08,1.34,mat="trim",off=0.11)
    s.band(X0,MX1,Y0,Y1,7.88,8.3,mat="trim",off=0.30)
    s.brackets(((X0-0.55,Y1),(X0-0.55,Y0)),8.3,n=11)
    s.brackets(((MX1,Y1+0.55),(X0,Y1+0.55)),8.3,n=8)
    s.brackets(((X0,Y0-0.55),(MX1,Y0-0.55)),8.3,n=8)
    s.band(MX1,RX1,-5.2,10.3,4.95,5.35,mat="trim",off=0.10)
    for dv in (-2.2,2.2):  # cast-iron entry lanterns
        s.box(X0-0.45,X0-0.10,cy+dv-0.17,cy+dv+0.17,3.55,4.25,"accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights estimated from nomination photo proportions / documented features; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":"HELD stage3 mean 3.4 footprintProblem none; stage5 pending-rejudge"}))

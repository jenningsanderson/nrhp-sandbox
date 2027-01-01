#!/usr/bin/env python3
"""Corning Opera House, 800 Davis Ave., Corning (93000954).
Evidence: nomination Section 7 + Photos viewed (NPS cache-first). 1902, 45x100 ft (13.7x30.5 m), 2.5-story brick + raised ashlar limestone basement, hipped roof behind low parapet, west facade 3 bays (north narrower, theater door), south facade 5 bays, pedimented cut SW corner with semicircular 2nd-floor metal bay, conical roof+ball, Opera House pediment, west 3-sided hip-roofed bay center, storefronts cast-iron pilasters, segmental brick hoodmolds 1/1 sash, clerestory diamond hopper windows, corbelled brick cornice, brick pilasters stone capitals, garlands above corner bay. Photos 1-3 exterior W/S/corner, rest interior.
Match/footprint: see README (footprintProblem evidence recorded there, never
left unchecked). Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'c5db4551-9e04-4035-b691-685298c0890d', 'version': 2, 'outline': [[-94.7337396, 40.9902422], [-94.7337386, 40.990305], [-94.7338301, 40.9903053], [-94.7342289, 40.9903088], [-94.7342547, 40.9903095], [-94.7342586, 40.9900585], [-94.7337336, 40.9900578], [-94.7337343, 40.9901886], [-94.7338409, 40.9901872], [-94.73384, 40.9902431], [-94.7337396, 40.9902422]]},
]
import math, sys
from pathlib import Path
REF="93000954"; NAME="Corning Opera House"; GERS="c5db4551-9e04-4035-b691-685298c0890d"
ANG=0; EAVE=10.6; TOTAL=13.2
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.28, 0.36, 0.42, 1]; TEXTURE="brick"
ANCHOR=(-94.73391993,40.9902206)
WKB="0103000000010000000b000000ee71f096f5ae57c03e0fa441c07e444005b4be92f5ae57c05b087250c27e444082148612f7ae57c01a47f652c27e4440cc51369bfdae57c073785270c27e4440cbdb6c07feae57c085b53176c27e4440a273c817feae57c03c50a73cba7e44407cfec57df5ae57c02a13c836ba7e4440059db580f5ae57c09fef0280be7e4440e77dd23ff7ae57c07b754474be7e4440c91f0c3cf7ae57c07acb3049c07e4440ee71f096f5ae57c03e0fa441c07e4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)


def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    # regular rectangle as vertical strips: no bowtie/X fan overdraw in render
    a,b=s.T(*seg[0]),s.T(*seg[1])
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    # flush regular sash: plain trim frame, glass, meeting rail, centre stile
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,mat,0.085)
    _strips(s,seg,t,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,"trim",0.11)
    _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.22,h0-0.04,h1+0.08,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,"accent",0.085)
    _strips(s,seg,t,w*0.62,h1-0.85,h1-0.18,"trim",0.11)
    if w>1.3: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    R(s,seg,t,w,h1+0.14,h1+0.58)  # transom
def A(s,seg,t,w,h0,h1):
    # segmental-arch sash: arched hoodmold behind regular strip glass + sill
    r=w/2; spring=h1-r*0.55
    L0=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(7):  # arched hoodmold as regular strips, no fan streaks
        x=((i+0.5)/7-0.5)*(w+0.3); top=spring+math.sqrt(max(0.01,(r+0.15)**2-x*x))*0.82+0.08
        _strips(s,seg,t+x/L0,(w+0.3)/7,h0-0.05,top,"trim",0.045,n=1)
    _strips(s,seg,t,w,h0,spring,"accent",0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.82
        _strips(s,seg,t+x/L,w/5,spring,top,"accent",0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1)
    _strips(s,seg,t,w+0.24,h0-0.14,h0-0.02,"trim",0.11)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    # opera block inside merged footprint: west x=-28.4, south y=-17.9, 30.5 deep E, 13.7 wide N, cut SW corner
    plan=[(-28.4,-14.9),(-25.4,-17.9),(2.1,-17.9),(2.1,-4.2),(-28.4,-4.2)]
    s.prism(plan,0,10.6,mat="wall")
    s.roof_hip(-27.9,1.7,-17.4,-4.7,10.75,12.9,7.5,over=0.05)  # hip behind parapet
    for i in range(len(plan)): s.seg(plan[i],plan[(i+1)%len(plan)],10.6,11.25,"wall",0.1)  # low parapet
    # semicircular corner bay at full scale, projecting SW of cut corner
    bc=(-27.54,-17.04)
    s.cyl(bc[0],bc[1],2.0,4.4,8.8,mat="trim",seg=18)
    s.cone(bc[0],bc[1],2.3,8.8,10.9,mat="roof",seg=18)  # conical cap
    s.cyl(bc[0],bc[1],0.3,10.9,11.55,mat="trim",seg=10)  # ball/finial
    for adeg in (180,225,270):
        a=math.radians(adeg); cx,cy=bc[0]+2.02*math.cos(a),bc[1]+2.02*math.sin(a)
        tx,ty=-math.sin(a),math.cos(a)
        R(s,((cx-tx*0.55,cy-ty*0.55),(cx+tx*0.55,cy+ty*0.55)),0.5,1.0,5.3,8.0)
    # west 3-sided bay, 2nd floor centre, enlarged
    s.prism([(-28.4,-9.0),(-29.7,-10.1),(-29.7,-12.1),(-28.4,-13.2)],4.5,8.4,mat="trim")
    s.pyramid(-29.05,-11.1,0.95,2.25,8.4,9.7)
    R(s,((-29.7,-10.1),(-29.7,-12.1)),0.5,1.1,5.2,8.0)
    R(s,((-28.4,-9.0),(-29.7,-10.1)),0.5,0.8,5.2,8.0); R(s,((-29.7,-12.1),(-28.4,-13.2)),0.5,0.8,5.2,8.0)
    W=((-28.4,-4.2),(-28.4,-14.9)); S=((-25.4,-17.9),(2.1,-17.9))
    E=((2.1,-17.9),(2.1,-4.2)); N=((2.1,-4.2),(-28.4,-4.2)); CUT=((-28.4,-14.9),(-25.4,-17.9))
    D(s,W,0.16,1.1,0.9,3.4)  # theater entrance, north bay
    for t in (0.5,0.84): R(s,W,t,3.4,1.0,3.9)  # storefronts
    D(s,W,0.84,1.0,0.9,3.2)
    for t in (0.16,0.5,0.84):
        A(s,W,t,1.15,5.2,8.2); R(s,W,t,0.8,9.0,10.0)  # 2nd + clerestory
    for t in (0.1,0.3,0.5,0.7,0.9):
        A(s,S,t,1.15,5.2,8.2); R(s,S,t,0.8,9.0,10.0)
    R(s,S,0.1,3.2,1.0,3.9)
    for t in (0.3,0.5,0.7): A(s,S,t,1.15,1.4,3.8)
    D(s,S,0.9,1.0,0.9,3.2); R(s,S,0.9,0.8,4.0,4.8)
    for t in (0.25,0.55,0.85): R(s,S,t,0.9,0.25,1.05)  # basement, regular
    for t in (0.2,0.5,0.8): R(s,W,t,0.9,0.25,1.05)
    D(s,CUT,0.5,1.4,0.9,3.6)  # corner entry under bay
    for t in (0.25,0.5,0.75):  # east end fenestrated
        A(s,E,t,1.15,5.2,8.2); R(s,E,t,1.0,1.4,3.8); R(s,E,t,0.8,9.0,10.0)
    for t in (0.15,0.38,0.62,0.85):  # north/rear fenestrated
        A(s,N,t,1.15,5.2,8.2); R(s,N,t,1.0,1.4,3.8)
    # ashlar basement, corbelled cornice + brackets, pilasters with stone capitals
    s.seg((-28.4,-4.2),(-28.4,-14.9),0,1.25,"trim",0.09); s.seg((-25.4,-17.9),(2.1,-17.9),0,1.25,"trim",0.09)
    s.seg((-28.4,-4.2),(-28.4,-14.9),10.15,10.6,"trim",0.2); s.seg((-25.4,-17.9),(2.1,-17.9),10.15,10.6,"trim",0.2)
    s.seg((-28.4,-14.9),(-25.4,-17.9),10.15,10.6,"trim",0.2)
    s.brackets(W,10.15,n=12); s.brackets(S,10.15,n=24)
    for u in (-21.5,-14.5,-7.5,-0.5):
        s.box(u-0.28,u+0.28,-18.12,-17.9,4.4,10.15,"wall"); s.box(u-0.36,u+0.36,-18.16,-17.9,9.75,10.15,"trim")
    for v in (-7.5,-11.1,-14.5):
        s.box(-28.62,-28.4,v-0.28,v+0.28,4.4,10.15,"wall"); s.box(-28.66,-28.4,v-0.36,v+0.36,9.75,10.15,"trim")
    for v in (-6.2,-9.0,-13.2): s.box(-28.58,-28.4,v-0.14,v+0.14,0.9,4.1,"trim")  # cast-iron storefront pilasters
    for u in (-20.0,-12.5,-5.0): s.box(u-0.14,u+0.14,-18.08,-17.9,0.9,4.1,"trim")
    # triangular Opera House pediment over cut corner + sign band + letter ticks + balls
    off=(-0.55,-0.55)
    p1=(CUT[0][0]+off[0],CUT[0][1]+off[1]); p2=(CUT[1][0]+off[0],CUT[1][1]+off[1])
    apex=((p1[0]+p2[0])/2,(p1[1]+p2[1])/2)
    s.B.g.triangle("wall",P(s.T(*p1),11.25),P(s.T(*p2),11.25),P(s.T(*apex),13.15))
    _strips(s,(p1,p2),0.5,3.6,11.35,12.15,"trim",0.1,n=6)
    for i in range(10): _strips(s,(p1,p2),0.18+i*0.07,0.24,11.55,11.95,"roof",0.14,n=1)
    for u,v in ((-28.2,-15.1),(-25.6,-17.7)): s.cyl(u,v,0.34,11.25,11.95,mat="trim",seg=10)
    for i in range(6): s.box(-28.0+i*0.42,-27.75+i*0.42,-17.55,-17.35,9.2,9.55,"trim")  # garland/rosettes
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"2.5 stories + raised basement, eave/parapet 10.6-11.25 m, hipped roof behind parapet, pediment apex 13.2 m, full-scale cut-corner semicircular bay with conical cap + ball and pediment.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-rejudge","heldReason":"stage-5 fix built, HELD pending independent re-judge; footprint merged with city hall/north commercial (1156.8 m2 vs opera 418 m2), opera modelled in SW portion (footprintProblem in README); anchor unverified"}))

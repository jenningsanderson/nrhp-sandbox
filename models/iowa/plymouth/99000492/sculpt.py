#!/usr/bin/env python3
"""Le Mars Central High School, Le Mars (99000492). Evidence: NPS nomination Text Section 7 read + Photos viewed (cache-first, paced fetch 2026-12-31, no 429). 1905 Colonial Revival school (Atchison & Edbrooke) 126ft front x 77ft deep facing east, two stories + basement standing 6ft8 above grade, very dark reddish-black Des Moines vitrified brick, white Bedford stone basement/trim, slate/tile roof, central portion projects 6ft; 1924 addition runs south then west, open-E, similar look, auditorium/gymnasium west; 1952 non-contributing Industrial addition 82x60ft glass block. Photos: east front pedimented centre, quoins, arched entrance with Palladian fan, regular tall classroom windows, basement windows, chimney; south 1924 wing long regular bays, parapet. Match: Top candidate bc72c277 (score 39.2, dist 0.8m, 3626m2, 70.9x93.2m) covers 1905 + 1924 + non-contributing 1952 complex: footprintProblem too-big; all masses modelled at footprint extent with 1905 east block distinguished, 1952 not separately legible. Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf beside itself. No generator, no photo textures. Stage-5 fix per JUDGE.md (2026-12-31 HELD 2.90): true pedimented projecting centre (gable triangle east, replaces pale pyramid), arched Palladian entrance moved to east front with steps/pilasters, alternating Bedford-stone quoins, dark glazing vs white stone trim, SE mass differentiated as pale glass-block grid (1952 volume, identity to verify), floating courtyard band removed. HELD pending re-judge."""
FOOTPRINTS=[{'gersId': 'bc72c277-4191-4e47-a0f0-e41f81c8edeb', 'version': 2, 'outline': [[-96.1681631, 42.7891773], [-96.1683977, 42.7891776], [-96.1683982, 42.7889569], [-96.1684545, 42.788957], [-96.1684546, 42.788902], [-96.1684552, 42.7886301], [-96.1689909, 42.7886308], [-96.1689915, 42.788336], [-96.1681715, 42.788335], [-96.1681713, 42.7884219], [-96.1681709, 42.788597], [-96.1681445, 42.788597], [-96.1681443, 42.7887078], [-96.1681235, 42.7887078], [-96.1681233, 42.7887825], [-96.1681232, 42.7888502], [-96.168146, 42.7888502], [-96.1681457, 42.7889521], [-96.1681636, 42.7889521], [-96.1681631, 42.7891773]]}]
import math, sys
from pathlib import Path
REF="99000492"; NAME='Le Mars Central High School'; GERS="bc72c277-4191-4e47-a0f0-e41f81c8edeb"
ANG=0; EAVE=11.2; TOTAL=13.4
WALL=[0.34, 0.2, 0.17, 1]; ROOF=[0.28, 0.27, 0.27, 1]; ACCENT=[0.82, 0.8, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-96.16831229, 42.78876428)
WKB="0103000000010000001400000037b9292fc30a58c06f1f03c3036545402f8e2507c70a58c02e5e87c503654540236d3e09c70a58c00eba298afc6445404c1762f5c70a58c0a379008bfc6445401777cdf5c70a58c0dfdfa0bdfa644540d5b551f8c70a58c01312c4d4f1644540953435bfd00a58c0254fa3daf16445405473b9c1d00a58c03621ad31e8644540a2276552c30a58c065a54929e86445400d688e51c30a58c0a0f94102eb644540e4e8e04fc30a58c0a35c1abff0644540252026e1c20a58c0a35c1abff064454090604fe0c20a58c0d08c8f60f4644540198c1189c20a58c0d08c8f60f464454085cc3a88c20a58c01d9430d3f6644540ba6ccf87c20a58c0b638190bf964454001bd70e7c20a58c0b638190bf9644540a29d2ee6c20a58c026cee561fc6445402b984231c30a58c026cee561fc64454037b9292fc30a58c06f1f03c303654540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1]); L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.2,h0-0.06,h1+0.06,"trim",0.055); _strips(s,seg,t,w,h0,h1,mat,0.08)
    _strips(s,seg,t,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.105); _strips(s,seg,t,0.07,h0,h1,"trim",0.105,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.2,h0-0.03,h1+0.07,"trim",0.055); _strips(s,seg,t,w,h0,h1,"accent",0.08)
    _strips(s,seg,t,w*0.6,h1-0.8,h1-0.16,"trim",0.105)
    if w>1.25: _strips(s,seg,t,0.08,h0,h1,"trim",0.105,n=1)
def A(s,seg,t,w,h0,h1):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.9
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.16)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.26,o,"trim",0.04); _strips(s,seg,t,w,h0,spring,"accent",0.08)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.92
        _strips(s,seg,t+x/L,w/5,spring,top,"accent",0.08,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.15,"trim",0.105,n=1)

def massing(s):
    s.walls(-6.0,13.0,10.0,45.5,0,10.6)               # 1905 block, east front (38m N-S ~126ft)
    s.roof_hip(-6.0,13.0,10.0,45.5,10.6,13.0,inset=8.0,over=0.35)
    s.walls(11.0,15.2,18.0,38.0,0,11.0)               # projecting central portion, east (projects 6ft documented)
    # true pediment (stage 5): gable triangle faces east, ridge runs west; replaces pale pyramid token
    s.roof_gable(11.0,15.2,18.0,38.0,11.0,12.9,axis="u",over=0.3,gable="trim")
    s.B.g.triangle("wall",P(s.T(15.52,20.5),11.18),P(s.T(15.52,35.5),11.18),P(s.T(15.52,28.0),12.55))  # tympanum inset
    s.walls(-11.5,13.6,-18.0,10.0,0,10.2)             # 1924 south-running section
    s.box(-11.5,13.6,-18.0,10.0,10.2,10.55,"roof")
    s.walls(-55.4,-11.5,-47.4,-14.8,0,10.2)           # 1924 west-running section / auditorium-gym
    s.box(-55.4,-11.5,-47.4,-14.8,10.2,10.55,"roof")
    s.walls(-11.5,11.5,-47.4,-18.0,0,10.4,mat="trim") # SE mass as pale glass-block volume (1952, stage 5; verify identity)
    s.box(-11.5,11.5,-47.4,-18.0,10.4,10.7,"roof")

def openings(s):
    E05=((15.2,18.0),(15.2,38.0))
    for t in (0.14,0.32,0.68,0.86):                   # centre bay is the entrance (stage 5)
        R(s,E05,t,1.5,4.6,7.4,mat="roof"); R(s,E05,t,1.5,8.0,10.1,mat="roof"); R(s,E05,t,1.2,1.0,3.2,mat="roof")
    A(s,E05,0.5,3.1,0.35,5.9)                         # arched Palladian entrance on east front (stage 5)
    D(s,E05,0.5,2.0,0.35,3.9); s.steps(E05,0.5,w=4.2,top=0.45,n=4)
    R(s,E05,0.5,1.7,6.3,9.9,mat="roof")
    for y in (13.0,16.0,40.5,43.5):
        seg=((13.0,y-1.4),(13.0,y+1.4)); R(s,seg,0.5,1.4,4.6,7.4,mat="roof"); R(s,seg,0.5,1.4,8.0,10.1,mat="roof")
    S24=((-55.4,-47.4),(-11.5,-47.4)); Sse=((-11.5,-47.4),(11.5,-47.4))
    for i in range(10):
        t=(i+0.5)/10; R(s,S24,t,1.5,4.4,7.2,mat="roof"); R(s,S24,t,1.5,7.8,9.8,mat="roof"); R(s,S24,t,1.1,1.0,3.0,mat="roof")
    for i in range(8):                                # glass-block grid, SE mass (stage 5)
        t=(i+0.5)/8
        for h0 in (1.2,4.2,7.2): R(s,Sse,t,1.7,h0,h0+2.2,mat="roof")
    E24=((13.6,-18.0),(13.6,10.0))
    for i in range(6):
        t=(i+0.5)/6; R(s,E24,t,1.5,4.4,7.2,mat="roof"); R(s,E24,t,1.5,7.8,9.8,mat="roof")
    W24=((-55.4,-14.8),(-55.4,-47.4))
    for i in range(6):
        t=(i+0.5)/6; R(s,W24,t,1.5,4.4,7.2,mat="roof"); R(s,W24,t,1.5,7.8,9.8,mat="roof")
    D(s,Sse,0.5,1.9,0.4,3.8); s.steps(Sse,0.5,w=3.6,top=0.5,n=4)

def refinement(s):
    s.band(-6.0,13.0,10.0,45.5,0,3.6,mat="trim",off=0.10)      # Bedford stone basement
    s.band(-6.0,13.0,10.0,45.5,7.55,7.85,off=0.12); s.band(-6.0,13.0,10.0,45.5,10.25,10.65,off=0.20)
    # stage 5: bands per actual mass only (floating courtyard rectangle removed)
    s.band(-55.4,-11.5,-47.4,-14.8,7.5,7.8,off=0.10); s.band(-11.5,13.6,-18.0,10.0,7.5,7.8,off=0.10)
    s.band(-55.4,-11.5,-47.4,-14.8,9.9,10.3,off=0.18); s.band(-11.5,13.6,-18.0,10.0,9.9,10.3,off=0.18)
    s.band(11.0,15.2,18.0,38.0,0,3.6,mat="trim",off=0.14)   # Bedford stone basement, centre projection
    s.band(11.0,15.2,18.0,38.0,10.55,11.05,off=0.24)        # stone entablature under pediment
    for y in (18.0,38.0):                                   # alternating quoins, projection corners (stage 5)
        for i in range(7):
            h0=3.7+i*1.02; s.box(14.75,15.45,y-0.45,y+0.45,h0,h0+0.52,"trim")
    for y in (10.0,45.5):                                   # quoins, 1905 block corners
        for i in range(7):
            h0=3.7+i*0.98; s.box(12.6,13.3,y-0.42,y+0.42,h0,h0+0.5,"trim")
    for y in (24.6,31.4): s.box(15.2,15.62,y-0.28,y+0.28,0.35,6.1,"trim")  # entrance pilasters
    s.chimney(2.0,40.0,11.6,13.4,w=1.95)              # chimney enlarged (photo)
    s.win(((15.2,38.0),(15.2,18.0)),0.5,1.9,11.25,12.35,"disc",mat="roof")  # half-round tympanum window

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1905 Colonial Revival school (Atchison & Edbrooke) 126ft front x 77ft deep facing east, two stories + basement standing 6ft8 above grade, very dark reddish-black Des Moines vitrifi')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","footprintProblem":"too-big"}))

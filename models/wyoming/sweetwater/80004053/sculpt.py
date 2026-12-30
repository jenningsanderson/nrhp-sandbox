#!/usr/bin/env python3
"""City Hall, 4th and B Sts., Rock Springs (80004053). Stage 5 fix of stage-3 HELD mean 2.60.
Evidence: 1894 City Hall/Fire Station irregular 2-story 90ft10x71ft10, 7 bays, red-stone foundation, rough grey sandstone, beltcourse, corbel cornice, truncated hip, steep gabled wall dormers each facade, right gable/flat garage parapet, 2 chimneys, bell-cast mansard cupola rear, flat first/arch second windows, bullseyes, recessed arch door/stairs, City Hall/Fire Station inscriptions. Kane 1979 photos: corner tower louvred belfry/round openings/steep spire, fire garage doors, separate round turret. Cached nomination text + photos viewed.
Match: 77ca743c v1 point-in 845m2 31.8x26.6 merged/oversize vs 27.7x21.9 documented at 4th/B; named current Rock Springs City Hall 88m east rejected; FOOTPRINTS unchanged, stage5 rebuilds inside documented envelope. footprintProblem too-big/merged; anchor unverified, never NRHP point.
u at 36deg from east, metres rel primary ring vertex-mean anchor. No args, writes candidate.gltf stage 5. No generator/textures.
"""
FOOTPRINTS=[{'gersId': '77ca743c-b757-48e3-b95e-6edad66554f9', 'version': 1, 'outline': [[-109.2205596, 41.5854822], [-109.220871, 41.5853154], [-109.2206764, 41.5851248], [-109.2203685, 41.5852942], [-109.2205596, 41.5854822]]}]
import math, sys
from pathlib import Path
REF="80004053"; NAME='City Hall'; GERS="77ca743c-b757-48e3-b95e-6edad66554f9"
ANG=36; EAVE=10.5; TOTAL=24.0
WALL=[0.62, 0.55, 0.47, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.45, 0.28, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-109.22060702000002, 41.58533976); WKB="01030000000100000005000000683403a61d4e5bc0f0b1aa14f1ca4440a1681ec0224e5bc02e6c729debca4440f03fe88f1f4e5bc00e0a945ee5ca444064247b841a4e5bc0edc49bebeaca4440683403a61d4e5bc0f0b1aa14f1ca4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR); T,_th=uv_transform(ANG)
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.5m total 24.0m; see README.')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Rebuilt inside documented 90ft10 x 71ft10 (27.7 x 21.9 m) envelope
    # centred in merged 31.8 x 26.6 m outline: main block, right gable
    # wing, flat parapeted garage section as distinct masses.
    s.walls(-13.5,6.5,-10.5,10.5,0,10.5)
    s.roof_hip(-13.5,6.5,-10.5,10.5,10.5,14.2,inset=6.0,over=0.35)
    s.box(-6.5,2.5,-3.5,3.5,14.2,14.65,"roof")
    s.walls(6.5,13.5,-10.5,2.0,0,8.5)
    s.roof_gable(6.5,13.5,-10.5,2.0,8.5,11.5,axis="v",over=0.3)
    s.walls(6.5,13.5,2.0,10.5,0,6.5)
    s.box(6.3,13.7,1.8,10.7,6.5,7.05,"wall")
    s.band(6.5,13.5,2.0,10.5,6.5,7.1,mat="trim",off=0.14)
    # Corner tower distinct from round turret: square stone shaft, octagon
    # louvred belfry with round openings, steep spire + finial.
    s.walls(9.7,13.5,6.7,10.5,0,15.0)
    s.band(9.7,13.5,6.7,10.5,14.55,15.05,mat="trim",off=0.16)
    s.cyl(11.6,8.6,2.15,15.0,18.4,mat="trim",seg=8)
    for a in (0,45,90,135,180,225,270,315):
        u=11.6+2.18*math.cos(math.radians(a)); v=8.6+2.18*math.sin(math.radians(a))
        s.box(u-0.34,u+0.34,v-0.34,v+0.34,15.7,17.7,"roof")
    for a in (90,0,180):
        u=11.6+2.2*math.cos(math.radians(a)); v=8.6+2.2*math.sin(math.radians(a))
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,17.85,18.35,"roof")
    s.cone(11.6,8.6,2.55,18.4,22.9,mat="roof",seg=8)
    s.cone(11.6,8.6,0.55,22.9,24.0,mat="accent",seg=8)
    # Separate smaller round turret on main facade.
    s.cyl(6.5,10.5,1.55,0,9.5,mat="wall",seg=12)
    s.cone(6.5,10.5,1.8,9.5,11.9,mat="roof",seg=12)
    for h0,h1 in ((1.8,4.6),(6.0,9.0)):
        s.box(6.05,6.95,11.85,12.15,h0,h1,"accent")
    # Bell-cast mansard cupola (stepped cones) on truncated hip, louvred.
    s.cyl(-2.0,0,1.95,14.5,16.1,mat="trim",seg=8)
    for a in (0,45,90,135,180,225,270,315):
        u=-2.0+1.98*math.cos(math.radians(a)); v=1.98*math.sin(math.radians(a))
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,15.0,15.9,"roof")
    s.cone(-2.0,0,2.45,16.1,17.7,mat="roof",seg=8)
    s.cone(-2.0,0,1.15,17.7,18.7,mat="roof",seg=8)
    s.cyl(-2.0,0,0.14,18.7,19.4,mat="accent",seg=8)
    # Two chimneys seated in roof slopes.
    s.chimney(-10.5,-5.5,10.4,15.4,w=0.9,mat="wall")
    s.chimney(4.0,6.0,10.8,15.0,w=0.9,mat="wall")
    # Main facade (v=+10.5): seven regular bays, flat first / arched second,
    # centre bay = recessed arched entry + steps + inscription plaque;
    # fire garage doors + plaque on flat section front.
    for i in range(7):
        u=-11.5+i*2.9
        if i!=3: s.win(((u-0.8,10.5),(u+0.8,10.5)),0.5,1.35,1.9,5.0)
        s.win(((u-0.8,10.5),(u+0.8,10.5)),0.5,1.35,6.1,9.7,"arch")
    s.win(((-4.0,10.5),(-1.6,10.5)),0.5,2.0,0.5,4.7,"arch")
    s.win(((-3.7,10.5),(-1.9,10.5)),0.5,1.6,0.5,4.1,"door")
    s.box(-4.6,-1.0,10.5,10.72,5.25,5.85,"trim")
    s.steps(((-4.3,10.5),(-1.3,10.5)),0.5,w=2.8,top=0.5,n=3)
    for u in (8.3,11.0):
        s.win(((u-1.15,10.5),(u+1.15,10.5)),0.5,2.3,0.2,4.3,"door")
    s.box(6.9,12.4,10.5,10.72,4.75,5.35,"trim")
    # Side/rear regular windows, bullseyes rear + right-wing gables.
    for v in (-7.5,-2.5,2.5,7.5):
        s.win(((-13.5,v-0.75),(-13.5,v+0.75)),0.5,1.25,1.9,5.0)
        s.win(((-13.5,v-0.75),(-13.5,v+0.75)),0.5,1.25,6.1,9.5,"arch")
    for u in (-10,-5,0,5):
        s.win(((u-0.75,-10.5),(u+0.75,-10.5)),0.5,1.25,1.9,5.0)
        s.win(((u-0.75,-10.5),(u+0.75,-10.5)),0.5,1.25,6.1,9.5,"arch")
    s.win(((-3.2,-10.5),(-1.2,-10.5)),0.5,1.4,7.6,9.0,"disc")
    s.win(((9.2,-10.5),(10.8,-10.5)),0.5,1.2,8.9,10.1,"disc")
    s.win(((9.2,2.0),(10.8,2.0)),0.5,1.2,8.9,10.1,"disc")
    # Steep gabled wall dormers reading on every facade, seated at eave.
    for u in (-9.5,-3.5,2.5): s.dormer(u,9.7,"N",9.7,w=2.1,h=2.3,depth=2.3)
    for u in (-9.5,-3.5,2.5): s.dormer(u,-9.7,"S",9.7,w=2.1,h=2.3,depth=2.3)
    for v in (-6,0,6): s.dormer(-12.7,v,"W",9.7,w=2.0,h=2.2,depth=2.2)
    # Red-stone foundation raised + cap, beltcourse, corbelled cornice.
    s.band(-13.5,13.5,-10.5,10.5,0,1.55,mat="accent",off=0.15)
    s.band(-13.5,13.5,-10.5,10.5,1.55,1.82,mat="trim",off=0.17)
    s.band(-13.5,6.5,-10.5,10.5,5.2,5.6,mat="trim",off=0.13)
    s.band(-13.5,6.5,-10.5,10.5,10.0,10.55,mat="trim",off=0.2)
    s.brackets(((-13.5,10.65),(6.5,10.65)),10.05,n=17)
    s.brackets(((-13.5,-10.65),(6.5,-10.65)),10.05,n=17)
    return s
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge","heldReason":"stage3 HELD mean 2.60; stage5 fix pending independent re-judge; see README"}))

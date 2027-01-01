#!/usr/bin/env python3
"""Zitterell, William J. and Hattie J., House, Webster City (96000057). Evidence: 1901 Queen Anne (Free Classic), builder W.J. Zitterell; two-story frame/weatherboard, sandstone foundation, asphalt roof; three porches, balcony, corner tower with conical roof, gazebo-like projection on wrap-around porch, main block hipped roof with four gables; blue-grey with white trim in recent listing description (nomination categories + summaries; pdfhost 503, photos not viewed).
Match: Assumptive nearest 9.7 m south of irregular 14.5x20.4 m / 230 m2 outline; size/irregularity fit a large Queen Anne with porches/tower and published coords fall at its south edge, neighbours smaller/regular. Front taken as south (Division St side, NRHP point side); tower/porch placement inferred, held unsure-match; anchor unverified.
u east, v north (axis-aligned outline). Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix (2026-12-31, photos now cached/viewed): second-floor 5 ft turret (r0.78) behind integrated round gazebo porch, four large roof gables + ridge cresting/finials, steep hip, gabled entry portico, reduced windowed rear wing; match still assumptive, held unsure-match."""
FOOTPRINTS=[
 {'gersId': '9105948a-9737-4f69-bb42-d7768274b576', 'version': 4, 'outline': [[-93.8247491, 42.4678025], [-93.824733, 42.4678022], [-93.824735, 42.4677476], [-93.8245768, 42.4677445], [-93.8245738, 42.4678275], [-93.8246113, 42.4678283], [-93.8246088, 42.4678967], [-93.8246718, 42.4678979], [-93.8246707, 42.4679276], [-93.8247444, 42.4679291], [-93.8247491, 42.4678025]]},
]
import math, sys
from pathlib import Path
REF="96000057"; NAME='Zitterell, William J. and Hattie J., House'; GERS="9105948a-9737-4f69-bb42-d7768274b576"
ANG=0; EAVE=6.9; TOTAL=11.6
WALL=[0.62, 0.66, 0.68, 1]; ROOF=[0.3, 0.31, 0.34, 1]; ACCENT=[0.22, 0.28, 0.34, 1]; TEXTURE="wood"
ANCHOR=(-93.82466747,42.46784039)
WKB="0103000000010000000b000000f3f972b0c87457c0573ecbf3e03b4540a5bbeb6cc87457c099ff46f1e03b454076374f75c87457c029644227df3b45409542c5ddc57457c02331410ddf3b4540dc0830d1c57457c0b05582c5e13b45405f5a796ec67457c0575238cce13b45409afffc63c67457c00234000ae43b4540bebb3a6cc77457c0fc2e1114e43b45400b9e9d67c77457c0a972350de53b4540c963bc9cc87457c061acca19e53b4540f3f972b0c87457c0573ecbf3e03b4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
_T0,_th=uv_transform(ANG)
def T(u,v): return _T0(u,v)
def _sculptor():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0); return s

def massing(s):
    s.walls(-6.6,6.6,-9.2,1.2,0,EAVE)                     # main two-storey block (south front)
    s.roof_hip(-6.6,6.6,-9.2,1.2,EAVE,10.6,inset=3.0,over=0.45)  # steep hipped roof
    s.walls(-4.6,0.8,1.2,8.2,0,5.8)                       # reduced rear (north) wing
    s.roof_gable(-4.6,0.8,1.2,8.2,5.8,8.1,axis="v",over=0.4)
    s.cyl(5.0,-7.6,0.78,3.6,8.9,mat="wall",seg=14)        # 5 ft turret, second floor only
    s.cone(5.0,-7.6,1.08,8.9,TOTAL,seg=14)                # conical turret spire
    s.box(-6.9,4.6,-11.0,-9.2,0,0.55,"trim")              # wrap porch deck, south
    s.box(6.6,8.0,-7.4,-2.0,0,0.55,"trim")                # wrap porch deck, east
    s.cyl(6.2,-9.6,2.0,0,0.55,mat="trim",seg=14)          # round gazebo deck, SE corner
    s.box(-7.05,4.8,-11.15,-9.05,3.35,3.62,"roof")        # porch roof south
    s.box(6.55,8.15,-7.4,-1.9,3.35,3.62,"roof")           # porch roof east
    s.cone(6.2,-9.6,2.4,3.35,4.7,seg=14)                  # gazebo bell/conical porch roof
    s.roof_gable(-3.7,-0.7,-11.25,-9.0,3.62,4.95,axis="v",over=0.12)  # entry portico gable
def openings(s):
    S=((-6.6,-9.2),(6.6,-9.2)); E=((6.6,-9.2),(6.6,1.2)); W=((-6.6,1.2),(-6.6,-9.2))
    s.win(S,0.34,1.25,0.55,3.05,"door"); s.steps(((-6.9,-11.0),(6.9,-11.0)),0.36,w=2.6,top=0.55,n=4)
    for u in (-5.2,-3.4,0.6,2.6):                         # regular sash, south
        s.win(S,(u+6.6)/13.2,1.05,1.0,3.0); s.win(S,(u+6.6)/13.2,1.05,4.15,6.25)
    for v in (-5.6,-2.6,0.2):
        s.win(E,(v+9.2)/10.4,1.05,1.0,3.0); s.win(E,(v+9.2)/10.4,1.05,4.15,6.25)
    for v in (-6.8,-3.8,-0.8):
        s.win(W,(1.2-v)/10.4,1.05,1.0,3.0); s.win(W,(1.2-v)/10.4,1.05,4.15,6.25)
    NW=((-4.6,8.2),(0.8,8.2)); NE=((0.8,1.2),(0.8,8.2)); WW=((-4.6,8.2),(-4.6,1.2))
    for u in (-3.4,-1.9,-0.4):                            # rear wing regular windows
        s.win(NW,(u+4.6)/5.4,0.95,1.0,2.9); s.win(NW,(u+4.6)/5.4,0.95,3.9,5.5)
    for v in (3.2,5.8):
        s.win(NE,(v-1.2)/7.0,0.95,1.0,2.9); s.win(NE,(v-1.2)/7.0,0.95,3.9,5.5); s.win(WW,(8.2-v)/7.0,0.95,3.9,5.5)
    s.win(((4.45,-8.32),(5.55,-8.32)),0.5,0.5,5.3,7.3)   # turret windows
    s.win(((5.72,-8.15),(5.72,-7.05)),0.5,0.5,5.3,7.3)
    for u in (-6.5,-4.3,-0.1,2.3,4.5): s.column(u,-10.85,0.55,3.35,r=0.15)
    for u in (-3.35,-1.05): s.column(u,-10.95,0.55,3.62,r=0.17)  # portico columns
    for v in (-6.4,-4.2,-2.4): s.column(7.85,v,0.55,3.35,r=0.15)
    for u,v in ((4.55,-10.75),(6.2,-11.45),(7.85,-10.75),(8.05,-9.0)):  # gazebo columns
        s.column(u,v,0.55,3.35,r=0.14)
    s.rail(((-5.6,-10.85),(1.6,-10.85)),3.62,4.45,n=13)   # balcony over porch
    s.dormer(-1.8,-8.9,"S",6.9,w=2.6,h=2.4,depth=2.2)     # four main roof gables
    s.dormer(6.3,-4.0,"E",6.9,w=2.6,h=2.4,depth=2.2)
    s.dormer(-6.3,-4.0,"W",6.9,w=2.6,h=2.4,depth=2.2)
    s.dormer(-1.8,0.9,"N",6.9,w=2.6,h=2.4,depth=2.2)
def refinement(s):
    s.band(-6.6,6.6,-9.2,1.2,0,0.65,mat="trim",off=0.08)  # sandstone foundation
    s.band(-6.6,6.6,-9.2,1.2,3.55,3.82,off=0.07)
    s.band(-6.6,6.6,-9.2,1.2,6.55,EAVE,off=0.12)          # eave cornice
    s.rail(((-3.4,-4.0),(3.4,-4.0)),10.6,11.05,n=13)      # ridge cresting
    for u in (-3.4,3.4): s.cone(u,-4.0,0.16,10.6,11.25,seg=8)  # cresting finials
    s.chimney(-2.8,-1.5,8.6,10.9,w=0.8,mat="accent")
    s.box(-3.4,1.8,-10.95,-9.25,3.62,3.78,"trim")         # balcony deck

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 'Eave 6.9 m, total 11.6 m; held pending re-judge (stage 5).')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
                      extras={"held":True,"stage":5,"status":"held-pending-re-judge"}))

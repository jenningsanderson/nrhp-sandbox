#!/usr/bin/env python3
"""Louisa County Courthouse, Main St., Wapello (81000253).
1928 courthouse (site of 1854 predecessor), brick, simplified Art Deco: symmetrical, slightly advanced end pavilions whose front facades carry large geometric forms and large panels with stylized eagles. Photo 1 (1980): long symmetrical front, central entrance, five tall grouped window bays over two main floors in stone-trimmed centre, end pavilions with triple narrow windows and eagle panels above, flat parapet with central stone tablet, brick chimney behind centre. Inventory: Main St between Franklin and Washington. Match: Index candidate 1a9c9b29 accepted: point-in-footprint, score 90, 669 m2 rotated rectangle 34.4x19.2 m (front NE, u axis -69.1 deg). footprintProblem: none. Anchor unverified (ring vertex-mean). u/v local metres about footprint ring vertex-mean anchor, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '1a9c9b29-6462-464f-8995-39ac4def314b', 'version': 1, 'outline': [[-91.1860884, 41.1788604], [-91.1863038, 41.1787992], [-91.1861575, 41.1785075], [-91.185942, 41.1785687], [-91.1860884, 41.1788604]]},
]
import math, sys
from pathlib import Path
REF="81000253"; NAME="Louisa County Courthouse"; GERS="1a9c9b29-6462-464f-8995-39ac4def314b"
ANG=-69.1; EAVE=11.0; TOTAL=13.2
WALL=[0.58, 0.44, 0.34, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.17, 0.21, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-91.18611602,41.17871924)
WKB="010300000001000000050000008f0a52dfe8cb56c05546c8e5e4964440b707c666eccb56c0864666e4e2964440ed992501eacb56c09d4b7155d9964440fb3c4679e6cb56c06c4bd356db9644408f0a52dfe8cb56c05546c8e5e4964440"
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
    s.walls(-13.8,20.7,-11.6,7.7,0,EAVE)                    # rotated rectangle, front v=7.7 (NE)
    s.box(-13.2,20.1,-11.0,7.1,EAVE,11.25,"roof")           # stage5: inset flat roof behind parapet (not hip)
    s.band(-13.8,20.7,-11.6,7.7,11.0,11.65,mat="trim",off=0.18)  # stage5: parapet rim above roof slab
    s.walls(-13.8,-7.6,7.7,9.0,0,11.5)                      # stage5: end pavilions advanced 1.3 m
    s.walls(14.5,20.7,7.7,9.0,0,11.5)
    s.walls(-1.6,8.5,7.7,8.45,0,11.7,mat="trim")            # stone centre front
    s.box(1.3,5.6,8.2,8.8,11.7,12.6,"trim")                 # central parapet tablet
    s.chimney(3.45,-2.0,11.2,13.2,w=1.5)                    # stage5: chimney lowered to total height
    s.box(1.2,5.7,8.15,9.6,0,0.8,"trim")
def openings(s):
    F=((-7.6,7.7),(14.5,7.7)); CF=((-1.6,8.45),(8.5,8.45))
    s.win(CF,0.5,2.0,0.8,3.9,"door"); s.steps(((5.7,9.6),(1.2,9.6)),0.5,w=4.0,top=0.8,n=5)
    for u in (-5.6,-3.4,10.4,12.6):                         # flanking grouped bays
        t=(u+7.6)/22.1; s.win(F,t,1.45,1.6,4.6); s.win(F,t,1.45,6.0,9.6)  # stage5: regular sash, not merged strips
    for u in (-0.2,1.9,5.0,7.1):                            # stone centre tall bays (door bay centre)
        t=(u+1.6)/10.1; s.win(CF,t,1.35,6.0,9.8)
    for u in (-0.2,7.1):
        t=(u+1.6)/10.1; s.win(CF,t,1.35,1.6,4.6)
    for u0 in (-13.8,14.5):                                 # pavilion triple windows + eagle panel
        P=((u0,9.0),(u0+6.2,9.0))
        for t in (0.28,0.5,0.72):
            s.win(P,t,0.85,1.8,4.4); s.win(P,t,0.85,6.2,9.2)
        s.win(P,0.5,3.4,9.55,11.35,mat="trim"); s.win(P,0.5,1.7,9.7,11.2,"disc")  # stage5: legible eagle panel
        for du in (0.7,5.5): s.box(u0+du-0.22,u0+du+0.22,8.95,9.18,9.55,11.35,"trim")  # geometric stepped forms
    for v in (-8.0,-4.0,0.0,4.0):                           # end elevations regular
        s.win(((-13.8,7.7),(-13.8,-11.6)),(7.7-v)/19.3,1.4,1.8,4.6)
        s.win(((-13.8,7.7),(-13.8,-11.6)),(7.7-v)/19.3,1.4,6.2,9.6)
        s.win(((20.7,-11.6),(20.7,7.7)),(v+11.6)/19.3,1.4,1.8,4.6)
        s.win(((20.7,-11.6),(20.7,7.7)),(v+11.6)/19.3,1.4,6.2,9.6)
    for u in (-10.0,-5.0,0.0,5.0,10.0,15.0):                # rear regular
        t=(20.7-u)/34.5; s.win(((20.7,-11.6),(-13.8,-11.6)),t,1.5,1.8,4.6); s.win(((20.7,-11.6),(-13.8,-11.6)),t,1.5,6.2,9.6)
def refinement(s):
    s.band(-13.8,20.7,-11.6,7.7,10.45,11.0,mat="trim",off=0.14)  # Deco frieze/parapet band
    s.band(-13.8,20.7,-11.6,7.7,5.15,5.6,mat="trim",off=0.1)
    s.band(-13.8,20.7,-11.6,7.7,0,1.1,mat="trim",off=0.09)

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Brick with pale stone centre/trim, flat roof behind parapet. Eave 11.0 m, parapet 11.65 m, tablet 12.6 m, chimney 13.2 m (photo proportion).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","heldReason":"Stage-5 fix: inset flat roof behind parapet rim + tablet, pavilions advanced with larger eagle panels/geometric forms, regular narrower sash, chimney to total height. Still held: side/rear fenestration regularised; pending independent re-judge.","footprintProblem":"none"}))

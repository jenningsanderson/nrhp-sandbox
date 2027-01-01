#!/usr/bin/env python3
"""Lyon County Courthouse, 3rd and Story Sts., Rock Rapids (79000913).
1916-17, Joseph Schwartz; loggia type, elongated plan ~110x71 ft, three-stage elevations, one-bay end pavilions, centred basement-level entrances; Bedford limestone (rusticated basement) lined with brick, mostly 2/2 sash with multi-light transoms, flat pilasters between windows on two-storey second stage, modillion cornice with wide frieze (blind medallions, triglyphs) below panelled parapet; main elevation nine-bay giant loggia with freestanding fluted columns, bronze doors recessed in slightly protruding vestibule with reclining stone lion above; side/rear slightly protruding centred frontispieces with paired pilasters, rear aedicular entrance. Photos: SE corner and main loggia front with columns, lion vestibule, parapet. Match: Index candidate 6c12e239 accepted: point-in-footprint, score 90, 670 m2, 32.0x20.8 m vs stated 33.5x21.6 m. footprintProblem: none. Anchor unverified (ring ver
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '6c12e239-81a2-4d44-b7e4-7c5989198bec', 'version': 2, 'outline': [[-96.1672971, 43.4301099], [-96.1676927, 43.4301099], [-96.1676927, 43.4299219], [-96.1672971, 43.4299219], [-96.1672971, 43.4301099]]},
]
import math, sys
from pathlib import Path
REF="79000913"; NAME="Lyon County Courthouse"; GERS="6c12e239-81a2-4d44-b7e4-7c5989198bec"
ANG=0; EAVE=13.6; TOTAL=14.8
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.18, 0.22, 0.26, 1]; TEXTURE="ashlar"
ANCHOR=(-96.16745534,43.43003470)
WKB="01030000000100000005000000cd4de5feb40a58c0c91759d70db74540ca91297abb0a58c0c91759d70db74540ca91297abb0a58c0c62a4aae07b74540cd4de5feb40a58c0c62a4aae07b74540cd4de5feb40a58c0c91759d70db74540"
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
    s.walls(-19.2,12.8,-12.5,8.3,0,EAVE)                    # elongated limestone block, loggia south
    s.box(-19.2,12.8,-12.5,8.3,EAVE,14.1,"roof")
    s.walls(-19.2,-15.6,-13.5,8.3,0,14.0)                   # stage5: end pavilions advanced
    s.walls(9.2,12.8,-13.5,8.3,0,14.0)
    s.walls(-5.2,-1.2,-13.6,-12.5,0,5.6,mat="trim")         # protruding entrance vestibule
    s.box(-5.1,-1.3,-13.55,-12.65,5.6,6.35,"trim")          # stage5: reclining lion body (elongated)
    s.box(-1.9,-1.2,-13.45,-12.8,6.35,7.05,"trim")          # lion head
    s.box(-5.2,-4.5,-13.5,-12.75,5.6,6.9,"trim")            # lion haunch
    for i in range(10):                                     # stage5: nine-bay giant loggia, thickened columns
        s.column(-14.6+i*2.62,-13.35,1.2,12.9,r=0.52)
    s.box(-15.4,10.0,-13.9,-12.7,12.9,13.7,"trim")          # stage5: deepened loggia entablature/frieze
    s.box(-6.2,-0.2,-14.8,-13.6,0,1.2,"trim")
def openings(s):
    S=((-15.6,-12.5),(9.2,-12.5))
    s.win(((-5.2,-13.6),(-1.2,-13.6)),0.5,2.0,1.2,4.6,"door")
    s.steps(((-0.2,-14.8),(-6.2,-14.8)),0.5,w=5.0,top=1.2,n=6)
    for i in range(9):                                      # loggia bays behind columns, 3 stages
        u=-13.3+i*2.62; t=(u+15.6)/24.8
        s.win(S,t,1.05,1.9,4.1); s.win(S,t,1.05,5.8,8.4); s.win(S,t,1.05,9.6,12.2)  # stage5: regular 2/2+transom sash, not strips
    for u0 in (-19.2,9.2):                                  # end pavilion windows
        P=((u0,-13.5),(u0+3.6,-13.5))
        for h0,h1 in ((1.9,4.1),(5.8,8.4),(9.6,12.2)): s.win(P,0.5,1.1,h0,h1)
    for v in (-8.5,-4.5,-0.5,3.5):                          # side elevations regular + pilaster rhythm
        for h0,h1 in ((1.9,4.1),(5.8,8.4),(9.6,12.2)):
            s.win(((-19.2,8.3),(-19.2,-12.5)),(8.3-v)/20.8,1.05,h0,h1)
            s.win(((12.8,-12.5),(12.8,8.3)),(v+12.5)/20.8,1.05,h0,h1)
    R=((12.8,8.3),(-19.2,8.3))
    s.win(R,(12.8-(-3.2))/32.0,1.9,1.2,4.6,"door")          # rear aedicular entrance
    for u in (-16.0,-11.0,-6.5,0.5,5.0,10.0):               # rear regular
        t=(12.8-u)/32.0
        for h0,h1 in ((5.8,8.4),(9.6,12.2)): s.win(R,t,1.05,h0,h1)
    for i in range(9):                                      # frieze blind medallions
        u=-13.3+i*2.62; s.win(((-15.6,-13.92),(9.2,-13.92)),(u+15.6)/24.8,1.1,13.75,14.45,"disc",mat="trim")  # stage5: larger frieze medallions on entablature face
def refinement(s):
    s.band(-19.2,12.8,-12.5,8.3,0,3.4,mat="trim",off=0.24)  # stage5: strengthened rusticated basement
    for h in (1.1,2.2): s.band(-19.2,12.8,-12.5,8.3,h,h+0.14,mat="trim",off=0.3)  # rustication joints
    s.band(-19.2,12.8,-12.5,8.3,4.75,5.15,mat="trim",off=0.11)
    s.band(-19.2,12.8,-12.5,8.3,13.0,13.6,mat="trim",off=0.17)  # modillion cornice
    s.band(-19.2,12.8,-12.5,8.3,14.1,14.8,mat="trim",off=0.22)  # stage5: deepened panelled parapet
    for i in range(10):                                     # flat pilasters, south stage
        u=-14.6+i*2.62; s.box(u-0.22,u+0.22,-12.72,-12.45,5.15,13.0,"trim")

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Bedford limestone, rusticated basement, flat roof behind panelled parapet. Eave/cornice 13.6 m, parapet 14.8 m (Overture height 8.61 m is eave-underestimate; photo proportion used).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","heldReason":"Stage-5 fix: thickened giant loggia columns, deepened entablature/frieze/parapet, elongated lion, regular narrower sash, rusticated basement/pavilions strengthened. Still held pending independent re-judge.","footprintProblem":"none"}))

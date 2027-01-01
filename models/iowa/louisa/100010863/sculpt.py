#!/usr/bin/env python3
"""Mellinger Memorial Library, 11 East Division Street, Morning Sun (100010863).
1937 (dedicated 30 May 1937), James Troup engineer; one-storey gray brick trimmed in white Bedford stone on raised basement (library top floor, city hall/fireplace room lower), four-storey square entrance tower with stone corner edges topped by rectilinear clock block (four clock faces, fluted corner pilasters) under low hipped roof; two windows each side of tower coupled vertically with raised-basement windows, upper stone lintels with projecting keystones (SAH Archipedia IA-01-ME316; Mellinger library history page). SW corner of Main and Division, so entrance front is north to Division St. NPS nomination not digitized: pdfhost returned a 1,965-byte stub image for both Text and Photos, saved as .notdigitized in cache. Match: Index candidate ad9a30c5 accepted: 262 m2, 24.9x12.9 m, 5.3 m from NRHP point, and its north tower projection (x -0.6..4.3, projecting 2.1 m) matches the SAH entran
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'ad9a30c5-841a-498e-bfc6-991349a63c63', 'version': 4, 'outline': [[-91.2551035, 41.0956504], [-91.2552622, 41.0956542], [-91.255266, 41.095565], [-91.2549729, 41.0955579], [-91.2549688, 41.0956539], [-91.255046, 41.0956558], [-91.2550453, 41.0956733], [-91.2551025, 41.0956747], [-91.2551035, 41.0956504]]},
]
import math, sys
from pathlib import Path
REF="100010863"; NAME="Mellinger Memorial Library"; GERS="ad9a30c5-841a-498e-bfc6-991349a63c63"
ANG=0; EAVE=5.4; TOTAL=14.4
WALL=[0.56, 0.55, 0.53, 1]; ROOF=[0.32, 0.33, 0.34, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-91.25509674,41.09563729)
WKB="010300000001000000090000001766a19d53d056c0b6ecb5453e8c4440ec39443756d056c0ce5c96653e8c4440f871344756d056c035d252793b8c444071b7da7951d056c0eeafc33d3b8c44400660a86851d056c0101e12633e8c4440703e75ac52d056c01c5602733e8c4440e89f85a952d056c0da4ccf053f8c44402fa86f9953d056c0fdc68d113f8c44401766a19d53d056c0b6ecb5453e8c4440"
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
    s.walls(-14.2,10.7,-8.8,2.0,0,EAVE)                      # raised-basement + library floor
    s.roof_hip(-14.2,10.7,-8.8,2.0,EAVE,6.25,6.5,over=0.25)  # stage5: lower/flatter hip behind parapet band
    s.walls(-0.6,4.3,-1.2,4.1,0,11.2)                       # four-storey entrance tower, N projection
    s.walls(-0.95,4.65,-1.5,4.45,11.2,13.2,mat="trim")      # stone clock block
    s.pyramid(1.85,1.45,3.05,3.2,13.2,TOTAL)                # low hipped cap
    s.box(-0.1,3.8,4.1,5.6,0,0.75,"trim")                    # entrance platform
    s.chimney(-9.5,-4.0,6.2,8.0,w=0.8)
def openings(s):
    N=((-14.2,2.0),(10.7,2.0)); TN=((-0.6,4.1),(4.3,4.1))
    TE=((4.3,-1.2),(4.3,4.1)); TW=((-0.6,4.1),(-0.6,-1.2))
    s.win(TN,0.5,1.7,0.75,3.4,"door"); s.steps(((3.8,5.6),(-0.1,5.6)),0.5,w=3.4,top=0.75,n=4)
    for u in (-9.7,-5.1,6.4,8.6):                           # stage5: two regular coupled bays each side of tower
        t=(u+14.2)/24.9
        s.win(N,t,1.4,2.9,4.9); s.win(N,t,1.3,0.7,2.1)
        s.box(u-0.85,u+0.85,1.95,2.18,4.9,5.12,"trim")      # stone lintel
        s.box(u-0.14,u+0.14,1.95,2.22,4.9,5.3,"trim")       # projecting keystone
    for h0,h1 in ((4.6,6.6),(7.6,9.8)):                     # tower windows N/E/W
        s.win(TN,0.5,1.15,h0,h1); s.win(TE,0.72,1.0,h0,h1); s.win(TW,0.28,1.0,h0,h1)
    CN=((-0.95,4.45),(4.65,4.45)); CE=((4.65,-1.5),(4.65,4.45)); CW=((-0.95,4.45),(-0.95,-1.5)); CS=((4.65,-1.5),(-0.95,-1.5))
    for seg in (CN,CE,CW,CS): s.win(seg,0.5,1.7,11.5,13.05,"disc")   # stage5: four clock faces
    for v in (-6.2,-3.2,-0.2):                              # regular side windows
        s.win(((-14.2,2.0),(-14.2,-8.8)),(2.0-v)/10.8,1.2,2.9,4.9)
        s.win(((10.7,-8.8),(10.7,2.0)),(v+8.8)/10.8,1.2,2.9,4.9)
    for u in (-11.0,-6.5,-2.0,2.5,7.0):                     # rear regular
        s.win(((10.7,-8.8),(-14.2,-8.8)),(10.7-u)/24.9,1.2,2.9,4.9)
def refinement(s):
    s.band(-14.2,10.7,-8.8,2.0,0,0.55,mat="trim",off=0.1)   # stage5: shrunk basement band (water table only)
    s.band(-14.2,10.7,-8.8,2.0,2.3,2.55,mat="trim",off=0.1) # basement/upper-floor stone course
    s.band(-14.2,10.7,-8.8,2.0,5.0,5.45,mat="trim",off=0.13)
    s.band(-0.6,4.3,-1.2,4.1,10.75,11.2,mat="trim",off=0.14)
    for u in (-0.6,4.3): s.box(u-0.16,u+0.16,3.85,4.22,0,11.2,"trim")  # tower stone corner edges
    for u,v in ((-0.95,4.45),(4.65,4.45),(-0.95,-1.5),(4.65,-1.5)):  # stage5: clock-block corner pilasters
        s.box(u-0.18,u+0.18,v-0.18,v+0.18,11.2,13.2,"trim")

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Gray brick, white Bedford stone trim, dark low hip roofs. Eave 5.4 m, main ridge 6.9 m, tower 11.2 m, clock block to 13.2 m, cap 14.4 m (proportion).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","heldReason":"Stage-5 fix: regular coupled front bays with lintels/keystones, shrunk basement band, four clock faces + corner pilasters, lowered main hip. Still held: nomination not digitized (NPS stub), roof/side-rear fenestration inferred; pending independent re-judge.","footprintProblem":"none"}))

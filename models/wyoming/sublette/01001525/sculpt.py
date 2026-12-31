#!/usr/bin/env python3
"""Church of St. Hubert the Hunter and Library, Bondurant (01001525) - CHURCH modelled. Evidence: Section 7 + photos viewed. One-story peeled-log church 1940-41, originally 64x32 ft, 88x32 ft with 1980 log addition connecting coal shed; saddle notches, green metal roof (c.1996), short bell tower pyramid cap west end, enclosed projecting gable vestibule west with half-log plank door, 3 sets of paired 6/6 sliding windows N+S, east stained-glass buck-deer window. Library (32x16 ft + 14x14 ell, 30 ft south) is a separate footprint, not modelled. Match: top candidate named 'Church of St. Hubert the Hunter', 1.3 m. u ENE along nave, front west.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'd4d8f76a-949d-4d9a-8973-9f1179464572', 'version': 1, 'outline': [[-110.4065305, 43.2014884], [-110.4065613, 43.2015178], [-110.4067478, 43.2014327], [-110.4066874, 43.2013672], [-110.4065345, 43.2014415], [-110.4065198, 43.2014278], [-110.4064152, 43.2014777], [-110.4064541, 43.2015256], [-110.4065305, 43.2014884]]},
]
import math, sys
from pathlib import Path
REF="01001525"; NAME="Church of St. Hubert the Hunter and Library"
GERS="d4d8f76a-949d-4d9a-8973-9f1179464572"
ANG=25; EAVE=3.6; TOTAL=10.3
WALL=[0.42, 0.32, 0.22, 1]; ROOF=[0.2, 0.38, 0.3, 1]; ACCENT=[0.18, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-110.406556325,43.201459837499996)
WKB="01030000000100000009000000e6948098049a5bc0fe42345fca9945406fd4af19059a5bc0eb47d455cb99454014aeec27089a5bc0286cf58bc89945407fac962a079a5bc0593e8166c6994540878c47a9049a5bc05247c7d5c89945404b8b9f6b049a5bc0abc0da62c89945403a26e6b4029a5bc0c82f7205ca994540cfb40e58039a5bc044a74297cb994540e6948098049a5bc0fe42345fca994540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6 m, ridge 6.0 m, bell tower pyramid 9.3 m, cross 10.3 m (stage-5 tower enlarged to photo proportion; 88x32 ft documented plan).')

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(-2,0)
    def win0(seg,w,h0,h1):
        s.B.rect(s.T(*seg[0]),s.T(*seg[1]),0.5,w,h0,h1,"accent",mullions=0)
    # STAGE1 massing: peeled-log church, documented overall 88x32 ft
    # (26.6 m incl. vestibule x 9.6 m modelled). Overture outline is
    # 205 m2 vs documented ~262 m2 and appears to cut the 1980
    # addition/vestibule; model follows the nomination (canonical),
    # footprint shortfall documented in README, anchor unverified.
    s.walls(-13,11,-4.8,4.8,0,3.6)
    s.roof_gable(-13,11,-4.8,4.8,3.6,6.0,axis="u",over=0.35)  # green metal, lower pitch stage 5
    s.walls(-15.6,-13,-2.1,2.1,0,3.0)                      # projecting gable vestibule
    s.roof_gable(-15.6,-13,-2.1,2.1,3.0,4.4,axis="u",over=0.3)
    s.walls(-14.1,-10.9,-1.6,1.6,3.2,7.6)                  # bell tower (stage-5 enlarged)
    s.pyramid(-12.5,0,1.95,1.95,7.6,9.3,mat="roof")        # pyramid cap
    # STAGE2/5 openings: exactly three sets of paired 6/6 sliding sash on
    # each of north and south elevations, identical (Section 7; stage 3
    # had four single wide windows per side).
    s.win(((-15.6,0.8),(-15.6,-0.8)),0.5,1.2,0,2.6,"door")  # half-log plank door
    for dv in (-0.4,0,0.4):                                 # plank grooves
        s.box(-15.78,-15.68,dv-0.035,dv+0.035,0.1,2.55,"wall")
    for u in (-8.0,-1.5,5.0):
        for du in (-0.58,0.58):
            win0(((u+du-0.45,-4.8),(u+du+0.45,-4.8)),0.85,1.25,2.85)
            win0(((u+du+0.45,4.8),(u+du-0.45,4.8)),0.85,1.25,2.85)
            for vv in (-4.92,4.92):                         # 6-light bars (2x3)
                s.box(u+du-0.04,u+du+0.04,vv-0.05,vv+0.05,1.25,2.85,"trim")
                for h in (1.78,2.32):
                    s.box(u+du-0.42,u+du+0.42,vv-0.05,vv+0.05,h-0.035,h+0.035,"trim")
    for vv,sgn in ((-2.1,-1),(2.1,1)):                      # vestibule 6-light side windows
        seg=((-15.2,vv),(-13.4,vv)) if sgn<0 else ((-13.4,vv),(-15.2,vv))
        win0(seg,0.9,1.5,2.5)
        s.box(-14.34,-14.26,vv+sgn*0.08-0.05,vv+sgn*0.08+0.05,1.5,2.5,"trim")
    # East stained-glass window (buck deer): larger arched light with
    # leading bars + central medallion; deer figure not modelled.
    s.win(((11,-1.15),(11,1.15)),0.5,2.0,1.0,4.05,"arch")
    s.box(11.08,11.2,-0.05,0.05,1.0,3.9,"trim")
    for h in (1.95,2.9):
        s.box(11.08,11.2,-0.95,0.95,h-0.04,h+0.04,"trim")
    s.win(((11,-0.42),(11,0.42)),0.5,0.8,2.0,2.85,"disc")
    for seg in (((-14.1,0.8),(-14.1,-0.8)),((-10.9,-0.8),(-10.9,0.8)),
                ((-13.3,-1.6),(-11.7,-1.6)),((-11.7,1.6),(-13.3,1.6))):
        s.win(seg,0.5,1.25,6.1,7.35)                       # bell openings
    s.box(-12.58,-12.42,-0.08,0.08,9.2,10.3,"trim")         # cross
    s.box(-12.58,-12.42,-0.45,0.45,9.72,9.9,"trim")
    # STAGE3/5 materials: concrete foundation, peeled-log courses,
    # alternating saddle-notch log ends, eave trim, entry steps.
    s.band(-13,11,-4.8,4.8,0,0.55,mat="trim",off=0.14)     # concrete foundation
    s.band(-15.6,-13,-2.1,2.1,0,0.55,mat="trim",off=0.14)
    for i in range(7):                                      # log courses
        h=0.72+i*0.42
        s.band(-13,11,-4.8,4.8,h,h+0.09,mat="wall",off=0.045)
        s.band(-15.6,-13,-2.1,2.1,h,h+0.09,mat="wall",off=0.045)
    for (u,v) in ((-13,-4.8),(-13,4.8),(11,-4.8),(11,4.8),(-15.6,-2.1),(-15.6,2.1)):
        for i in range(7):                                  # saddle-notch ends, alternating
            h0=0.5+i*0.44
            if i%2==0: s.box(u-0.38,u+0.38,v-0.22,v+0.22,h0,h0+0.3,"wall")
            else: s.box(u-0.22,u+0.22,v-0.38,v+0.38,h0,h0+0.3,"wall")
    s.band(-13,11,-4.8,4.8,3.35,3.62,mat="accent",off=0.12)
    s.steps(((-15.6,1.0),(-15.6,-1.0)),0.5,w=2.0,top=0.45,n=2)
    s.box(-15.78,-15.6,-1.5,1.5,2.75,3.15,"trim")           # sign board
    return s

if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"pending-rejudge","heldReason":'stage-5 judge fixes applied, pending independent re-judge; church only (library separate footprint unmodelled - coordinator decision), footprint smaller than documented plan, anchor unverified'}))

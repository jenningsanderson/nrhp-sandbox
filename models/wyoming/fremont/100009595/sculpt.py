#!/usr/bin/env python3
"""St. Andrew's Episcopal Church, 90 East Forbes St., Atlantic City (100009595).
Evidence: NPS Text+Photos PDFs are not-digitized placeholders (fetched
2026-12-30, 1965-byte PNG), so substitute evidence is labelled as such:
Episcopal Diocese of Wyoming page (original log church built 1912) and two
substitute photos viewed/cached in shared Wyoming NPS cache
(100009595-substitute-erenow-2000.jpg, Aug 2000; -wyomingtales-1977.jpg).
They show a one-story horizontal-log nave, white corner boards/window trim,
stone foundation, dark shingled gable roof, white clapboard centre entry
tower on the front gable with red door, raised stair, open belfry with bell,
gabled belfry cap (1977 photo) and cross, tall rectangular side windows, brick
chimney toward rear. Point-in-footprint ML rectangle 18.8x8.2 m; tower/stair
protrusion not in outline, modelled at west gable (orientation provisional,
no digitized nomination to confirm). Anchor = footprint ring vertex-mean,
never NRHP point. No arguments; writes candidate.gltf beside itself. No
generic generator, no photo textures. Stage 5 judge fix; pending-rejudge, still held."""
FOOTPRINTS=[{'gersId': '006c4450-bcf1-4827-9d9e-b82a047f0ba3', 'version': 4, 'outline': [[-108.730791, 42.49758], [-108.730563, 42.497565], [-108.730555, 42.497639], [-108.730782, 42.497654], [-108.730791, 42.49758]]}]
import math, sys
from pathlib import Path
REF="100009595"; NAME="St. Andrew's Episcopal Church"
GERS="006c4450-bcf1-4827-9d9e-b82a047f0ba3"
ANG=-5; EAVE=3.9; TOTAL=10.0
# dark brown-black logs (substitute photos)
WALL=[0.17,0.12,0.09,1]; ROOF=[0.24,0.22,0.20,1]; ACCENT=[0.55,0.13,0.10,1]; TEXTURE="clapboard"
ANCHOR=(-108.73067275,42.4976095)
WKB="01030000000100000005000000834d9d47c52e5bc0649291b3b03f4540bb2a508bc12e5bc02f51bd35b03f4540793bc269c12e5bc0691b7fa2b23f45405aa0dd21c52e5bc09e5c5320b33f4540834d9d47c52e5bc0649291b3b03f4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# local u east along nave / v north; footprint u -9.38..9.4, v -4.1..4.1
U0,U1,V0,V1=-9.38,9.4,-4.1,4.1

def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 1 massing: log nave, gable roof ridge E-W, white entry tower west
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,6.8,axis="u",over=0.35,gable="wall")
    s.walls(-10.55,-8.55,-1.45,1.45,0,6.15,mat="trim")   # clapboard tower
    s.box(-10.7,-8.4,-1.6,1.6,6.15,6.32,"trim")          # tower cap slab
    if stage>=2:
        # Stage 2 openings/features
        # Tall side windows: substitute photos show ONE long side only.
        # Stage 5 removes the invented mirrored far side (north, V1);
        # the photographed side is modelled south (V0), orientation
        # provisional. Far-side openings are omitted as undocumented,
        # not asserted absent.
        for v in ((V0,) if stage>=5 else (V1,V0)):
            seg=((U0,v),(U1,v)) if v==V1 else ((U1,v),(U0,v))
            for u in (-6.2,-2.4,1.6,5.6):
                t=(u-U0)/(U1-U0) if v==V1 else (U1-u)/(U1-U0)
                if stage>=5:  # wide white frame backing, per photos
                    s.B.poly(T(*seg[0]),T(*seg[1]),t,1.3,
                             [(-.5,1.08),(.5,1.08),(.5,3.32),(-.5,3.32)],"trim",0.04)
                s.win(seg,t,0.95,1.25,3.15,"rect",mat="roof")
        west=((U0,V1),(U0,V0))
        for t in (0.16,0.84):                            # front windows flanking tower (1977 photo)
            if stage>=5:
                s.B.poly(T(*west[0]),T(*west[1]),t,1.3,
                         [(-.5,1.08),(.5,1.08),(.5,3.32),(-.5,3.32)],"trim",0.04)
            s.win(west,t,0.95,1.25,3.15,"rect",mat="roof")
        if stage<5:  # centred rear window was invented symmetry; removed stage 5
            east=((U1,V0),(U1,V1))
            s.win(east,0.5,1.0,1.3,3.2,"rect",mat="roof")
        tower_west=((-10.55,1.45),(-10.55,-1.45))
        s.win(tower_west,0.5,1.05,0.95,3.15,"door")      # red door (accent)
        s.steps(tower_west,0.5,w=1.9,top=0.95,n=5)       # raised stair
        # open belfry: corner posts, bell, cap, cross
        for u in (-10.4,-8.7):
            for v in (-1.3,1.3):
                s.column(u,v,6.3,7.85,r=0.09,mat="trim")
        s.cyl(-9.55,0,0.34,6.75,7.45,mat="roof",seg=10)  # bell
        if stage>=5:
            # Gabled belfry cap per 1977 substitute photo (gable end over
            # the door, ridge E-W along nave), white gable ends.
            s.roof_gable(-10.6,-8.5,-1.55,1.55,7.85,9.05,axis="u",over=0.18,gable="trim")
        else:
            s.pyramid(-9.55,0,1.45,1.65,7.85,9.05,mat="roof")
        s.box(-9.62,-9.48,-0.07,0.07,9.0,10.0,"trim")    # cross upright
        s.box(-9.62,-9.48,-0.42,0.42,9.55,9.69,"trim")   # cross arm
        s.chimney(6.6,-1.6,4.9,7.55,w=0.62,mat="roof" if stage>=5 else "accent") # weathered brick chimney, rear slope
        if stage<5:
            # access ramp: asserted without a dated source; removed stage 5
            s.box(-11.9,-10.55,-2.15,-1.45,0.55,0.72,"trim")
    if stage>=3:
        # Stage 3 materials/refinement: stone foundation, log courses,
        # white corner boards and eave trim
        s.band(U0,U1,V0,V1,0.0,0.55,mat="roof",off=0.07)  # stone foundation tone
        for i in range(1,8):
            h=0.55+i*0.42
            s.seg((U0,V1),(U1,V1),h,h+0.055,"roof",off=0.03)  # log shadow courses
            s.seg((U1,V0),(U0,V0),h,h+0.055,"roof",off=0.03)
        for u in (U0,U1):
            for v in (V0,V1):
                s.box(u-0.13,u+0.13,v-0.13,v+0.13,0.5,EAVE,"trim")  # corner boards
        s.band(U0,U1,V0,V1,EAVE-0.16,EAVE,mat="trim",off=0.06)
        if stage>=5:
            # White clapboard front gable flanking the tower (1977/2000
            # substitute photos); rear gable finish undocumented, left log.
            s.B.g.triangle("trim",P(T(U0-0.04,V0),EAVE),P(T(U0-0.04,V1),EAVE),P(T(U0-0.04,0),6.8))
        # stair railings
        s.rail(((-11.75,0.95),(-10.6,0.95)),0.55,1.75,n=5)
        s.rail(((-11.75,-0.95),(-10.6,-0.95)),0.55,1.75,n=5)
    return s

EXTRAS={"held":True,"heldReason":"NPS nomination not digitized, substitute evidence only; tower orientation provisional; far-side/rear openings undocumented and omitted; pending-rejudge"}
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated from substitute photos; NPS nomination not digitized; see README.",
 photo_credit="Substitute photos (NPS not digitized): erenow.org 2000 / wyomingtalesandtrails.com 1977")
if __name__=="__main__":
    # Stage 5: coloured dark-log texture (no near-white texture x factor,
    # so logs read dark in render/glTF alike). Candidate must equal
    # rounds/stage-5.gltf.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras=EXTRAS))

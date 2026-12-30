#!/usr/bin/env python3
"""Evidence: nomination Section 7 + Photos viewed (front north + east side
three-quarter; captions view to south/southeast/southwest). Buff-brick post
office (1939) on raised concrete basement, symmetrical five-bay flat-arched
front (north), centered slightly recessed entry with double doors, nine-light
transom fronted by ornate brass grille with low-relief eagle, granite steps/
landing flanked by square limestone buttresses with free-standing torch-motif
lanterns, identical triple-hung 6-light window bays over plain limestone
panels, plain limestone frieze + slightly projecting molded cornice, flat
built-up tar roof, UNITED STATES POST OFFICE lettering in frieze (photo).
East side photo: tall windows, one narrow window, basement windows.
Match: top candidate ba2d4a73 named 'United States Post Office',
point-in-footprint, 20.14 x 18.82 m, height 5.78 m. u east along front,
v north (front at +v). Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no
photo textures."""
FOOTPRINTS=[
 {'gersId': 'ba2d4a73-1680-4bee-a4c7-d9e3f37d8d1f', 'version': 2, 'outline': [[-108.0527764, 44.4886939], [-108.05303, 44.4886963], [-108.0530332, 44.4885261], [-108.0527797, 44.4885236], [-108.0527764, 44.4886939]]},
]
import math, sys
from pathlib import Path

REF = "87000780"; NAME = "US Post Office--Greybull Main"
GERS = "ba2d4a73-1680-4bee-a4c7-d9e3f37d8d1f"
ANG = 0.8; EAVE = 5.8; TOTAL = 6.05
WALL = [0.76, 0.66, 0.5, 1]; ROOF = [0.36, 0.34, 0.32, 1]  # palette in README
ACCENT = [0.22, 0.26, 0.3, 1]; TEXTURE = "brick"
ANCHOR = (-108.05290482, 44.48860998)
WKB = "010300000001000000050000000a0044b060035bc09a208f858d3e46403eedf0d764035bc08e16b1998d3e46408be65ce564035bc0085ff305883e464022591bbe60035bc07fa9faf0873e46400a0044b060035bc09a208f858d3e4640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)
    def strip(seg, t, w, h0, h1, mat="trim", off=0.16):
        s.B.poly(s.T(*seg[0]), s.T(*seg[1]), t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, off)
    # Stage 1 massing: flat-roof block on raised basement
    s.walls(-10.07,10.07,-9.41,9.41,0,EAVE)
    s.box(-10.07,10.07,-9.41,9.41,EAVE-0.25,EAVE,"roof")   # flat built-up roof slab
    # Stage 2 openings/features
    front=((-10.07,9.41),(10.07,9.41)); rear=((10.07,-9.41),(-10.07,-9.41))
    east=((10.07,-9.41),(10.07,9.41)); west=((-10.07,9.41),(-10.07,-9.41))
    for d in (-6.45,-3.22,3.22,6.45):                      # four window bays
        s.win(front,0.5+d/20.14,1.45,1.95,4.95)
        strip(front,0.5+d/20.14,1.45,0.95,1.8,mat="trim",off=0.09)  # limestone panel below
        strip(front,0.5+d/20.14,1.75,4.98,5.16,mat="trim",off=0.1)  # flat arch head
    strip(front,0.5,2.1,1.0,5.1,mat="trim",off=0.04)       # recessed entry surround
    s.win(front,0.5,1.65,1.05,3.45,"door")                 # double doors
    s.win(front,0.5,1.65,3.62,4.95)                        # nine-light transom
    s.win(front,0.5,0.95,3.95,4.9,"disc",mat="roof")       # brass eagle grille medallion
    for d in (-0.55,0.55):
        strip(front,0.5+d/20.14,0.12,3.62,4.95,mat="roof",off=0.18)
    s.steps(front,0.5,w=3.1,top=1.05,n=5)                  # granite steps/landing
    for d in (-1.75,1.75):                                 # limestone buttresses + torch lanterns
        s.box(d-0.42,d+0.42,9.41,10.25,0,1.55,"trim")
        s.column(d,9.85,1.55,2.25,r=0.09,mat="accent")
        s.cyl(d,9.85,0.24,2.25,2.75,mat="trim",seg=10)
        s.cone(d,9.85,0.34,2.75,3.05,mat="accent",seg=10)
    for seg in (east,west):                                # side tall windows + narrow (east photo)
        for v,w in ((6.2,1.35),(2.2,1.35),(-1.2,0.65),(-4.8,1.35)):
            t=(v+9.41)/18.82 if seg is east else (9.41-v)/18.82
            s.win(seg,t,w,1.95,4.95)
            strip(seg,t,w,0.95,1.8,mat="trim",off=0.09)
    for d in (-6.0,-2.0,2.0):                              # rear windows (generic)
        s.win(rear,0.5+d/20.14,1.35,1.95,4.6)
    s.win(rear,0.8,1.7,0.75,3.2,"door")                    # rear loading door (generic)
    for seg,ts in ((front,(0.12,0.3,0.7,0.88)),(east,(0.25,0.6)),(west,(0.25,0.6))):
        for t in ts:
            s.win(seg,t,1.1,0.3,0.9)                       # basement windows
    # Stage 3 materials/refinement: basement, frieze lettering, cornice/parapet
    s.band(-10.07,10.07,-9.41,9.41,0,0.92,mat="trim",off=0.05)   # raised concrete basement
    s.band(-10.07,10.07,-9.41,9.41,0.92,1.08,mat="trim",off=0.1) # water table
    s.band(-10.07,10.07,-9.41,9.41,5.14,5.62,mat="trim",off=0.08) # limestone frieze
    front=((-10.07,9.41),(10.07,9.41))
    for i in range(21):                                    # UNITED STATES POST OFFICE ticks
        strip(front,0.5+(i-10)*0.46/20.14,0.22,5.28,5.5,mat="accent",off=0.14)
    s.band(-10.07,10.07,-9.41,9.41,5.62,TOTAL,mat="trim",off=0.17) # molded cornice cap
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "One story on raised concrete basement, flat built-up roof: eave/frieze 5.8 m, cornice cap 6.05 m (Overture height 5.78 m).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"stage": 3, "status": "pending-judge",
                              "heldReason": 'pending-judge; named point-in-footprint match; anchor unverified'}))

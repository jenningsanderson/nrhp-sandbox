#!/usr/bin/env python3
"""Delfelder Schoolhouse (Delfelder Hall), N of Riverton (78002826) -- stage-5 fix.
Evidence read/seen: cached NPS nomination Section 7 + Photos (1976 west
view viewed 2026-12-30). Documented: 82 ft 5 in x 24 ft 5 in one-story
stucco hall facing west, hipped asbestos-shingle roof intersected mid-west
by a cross gable over the main double-door entry, small brick chimney and
two metal ridge ventilators, fourteen west window openings and a large
transom all boarded up, small shed-roofed rear (east) addition with a
smaller gable-roofed addition behind. Named footprint is far larger than
the documented building (470.3 m2, 20.1x39.4 m envelope): footprint_problem
too-big, placement within it provisional -- stage-3 judge (3.0, HELD) named
that placement the largest discrepancy, and no aerial/corrected outline in
the cached evidence fixes it, so FOOTPRINTS, anchor and placement are
unchanged and still flagged. Stage 5 fixes what the evidence does settle:
fourteen west openings TOTAL (6 + 6 side bands + 2 flanking the doors in
the entry bay) as pale flat boarded panels with boarded transom, no dark
multi-pane glazing or battens; lower main roof toward the photo pitch;
cross gable enlarged, shallow entry, genuinely intersecting the main roof;
plain stucco (no ashlar, no trim bands); invented end/rear windows and rear
door removed (rear additions kept as blank massing, sizes estimated).
Anchor = footprint ring vertex-mean, never the NRHP point. Local frame
u east / v north. No arguments; writes candidate.gltf beside itself.
No generic generator, no photo textures, no Mapillary.
Status HELD, stage-5 PENDING-REJUDGE."""
FOOTPRINTS=[
 {'gersId': '1bcf1315-93e7-4bab-b26d-e9b216781a5d', 'version': 1, 'outline': [[-108.3607267, 43.0837354], [-108.3607292, 43.0838197], [-108.3609488, 43.0838162], [-108.3609414, 43.0835684], [-108.3609748, 43.0835678], [-108.3609718, 43.0834651], [-108.3608258, 43.0834674], [-108.3608338, 43.0837337], [-108.3607267, 43.0837354]]},
]
import sys
from pathlib import Path
REF="78002826"; NAME="Delfelder Schoolhouse"
GERS="1bcf1315-93e7-4bab-b26d-e9b216781a5d"
ANG=0; EAVE=3.4; TOTAL=4.9
WALL=[0.78, 0.72, 0.60, 1]; ROOF=[0.28, 0.26, 0.24, 1]
ACCENT=[0.32, 0.22, 0.17, 1]; TEXTURE="stucco"
ANCHOR=(-108.360869,43.0836467)
WKB="01030000000100000009000000d1d2702516175bc03d4272d7b78a4540952ded2f16175bc059219b9aba8a4540f3e1fec819175bc000f03e7dba8a45407031f5a919175bc0517d8c5eb28a4540872b0c361a175bc0d4ff8359b28a4540cff176291a175bc0be6d01fcae8a454065a318c517175bc01ea44c0faf8a4540a692a6e617175bc05b892fc9b78a4540d1d2702516175bc03d4272d7b78a4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# documented main block 25.1 m N-S (v) x 7.45 m E-W (u), west strip of the
# too-big footprint; exact placement provisional (see docstring/README)
U0,U1,V0,V1=-5.5,1.95,-12.55,12.55
UC=(U0+U1)/2  # ridge line

def boarded(s,u,v,w,h0,h1):
    # Pale flat boarded panel on a west-facing wall at u, centred v:
    # no trim surround, mullions or battens (documented boarded state).
    s.B.rect(s.T(u,v+w/2),s.T(u,v-w/2),0.5,w,h0,h1,mat="trim",
             trim=False,mullions=0)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Main hall at documented size, low hipped roof (photo pitch).
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=3.4,over=0.5)
    # Shallow west entry bay; its cross gable runs east into and
    # intersects the main hipped roof, same roof material.
    s.walls(U0-0.45,U0+0.1,-3.1,3.1,0,3.3)
    s.roof_gable(U0-0.45,U0+3.4,-3.6,3.6,3.3,4.85,axis="u",over=0.3)
    # Rear additions: documented existence/form, sizes estimated, blank.
    s.walls(U1,U1+3.1,-3.4,1.6,0,2.75)                 # shed addition
    s.roof_shed_u(U1-0.1,U1+3.1,-3.4,1.6,3.3,2.75,over=0.25)
    s.walls(U1+3.1,U1+5.3,-2.6,0.6,0,2.6)              # gable addition
    s.roof_gable(U1+3.1,U1+5.3,-2.6,0.6,2.6,3.6,axis="u",over=0.25)
    # West elevation: fourteen openings total, all boarded.
    for sgn in (1,-1):
        for i in range(6):                              # side bands 6+6
            boarded(s,U0,sgn*(4.45+i*1.45),1.32,1.15,2.95)
        boarded(s,U0-0.45,sgn*2.15,1.05,1.55,2.8)      # flanking doors
    # Double door + large boarded transom, shallow steps (photo).
    a,b=s.T(U0-0.45,3.1),s.T(U0-0.45,-3.1)
    # Plain double door: no glazed panel (boarded transom is separate).
    s.B.poly(a,b,0.5,1.94,[(-.5,0.16),(.5,0.16),(.5,2.68),(-.5,2.68)],"trim",0.055)
    s.B.poly(a,b,0.5,1.7,[(-.5,0.2),(.5,0.2),(.5,2.6),(-.5,2.6)],"accent",0.075)
    s.B.poly(a,b,0.5,0.08,[(-.5,0.2),(.5,0.2),(.5,2.6),(-.5,2.6)],"trim",0.09)
    boarded(s,U0-0.45,0,1.9,2.72,3.18)
    s.steps(((U0-0.45,3.1),(U0-0.45,-3.1)),0.5,w=2.4,top=0.25,n=2)
    # Brick chimney + two metal ridge ventilators, photo ridge positions
    # (chimney north of centre, ventilators toward each end).
    s.chimney(UC,4.8,4.6,5.9,w=0.6,mat="accent")
    for v in (-7.2,8.6):
        s.cyl(UC,v,0.22,4.75,5.4,mat="accent",seg=10)
        s.cone(UC,v,0.4,5.4,5.75,mat="roof",seg=10)
    # North/south ends and rear blank: no documented openings there.
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights estimated from nomination photo proportions; rear addition sizes estimated; placement provisional, see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5,
        extras={"held":True,"heldReason":"named footprint too-big, placement provisional; stage-5 pending-rejudge"}))

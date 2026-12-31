#!/usr/bin/env python3
"""Triangle X Barn, Moose (98001042) -- stage-5 fix.
Evidence: NPS nomination Section 7 + continuation and Photos (cache
2026-12-31; south gable view to NE, north view to SW, notching detail),
re-viewed for stage 5. One-and-one-half story log barn (1928): ten
dovetailed log courses, six square-notched half-story courses, red
random-width vertical-plank gable ends, unpainted vertical-plank steep
gable roof, LARGE open hay hood (roof planes extended beyond the south
gable peak on diagonal struts) over a substantial bottom-hinged hay
door. South: centred plank door, east six-light fixed sash, west
window glazing removed. North: double-leaf door, half-height loft
door, exterior ladder. East/west blank; corral not modelled.
Stage-4 judge (mean 2.70, footprint 2.0): provisional identity is the
gating defect -- nearest unnamed footprint only, similar outbuildings
within 25 m, no corroboration. Stage 5 does NOT rematch: FOOTPRINTS
and anchor preserved exactly, footprint_problem provisional and anchor
unverified stand until identity is corroborated. Geometry fixes:
steeper roof/lower eave, enlarged open hay hood + legible plank hay
door, differentiated smaller south windows, weathered grey-brown logs,
subdued gable plank joints, enlarged alternating corner log ends.
No arguments; writes candidate.gltf and rounds/stage-5.gltf
(byte-identical); rounds/stage-1..3 preserved. Stage 5 pending
re-judge, publishable false. No generator/photo textures/Mapillary.
"""
FOOTPRINTS=[{'gersId': '85cc7cc3-be6c-4bfc-bbfa-449f4b5f46bd', 'version': 1, 'outline': [[-110.5675593, 43.7648418], [-110.5676601, 43.7648423], [-110.567661, 43.7647525], [-110.5675602, 43.764752], [-110.5675593, 43.7648418]]}]
import sys
from pathlib import Path
REF="98001042"; NAME="Triangle X Barn"
GERS="85cc7cc3-be6c-4bfc-bbfa-449f4b5f46bd"
ANG=0; EAVE=3.0; TOTAL=7.55
WALL=[0.63, 0.55, 0.45, 1]; ROOF=[0.46, 0.43, 0.39, 1]; ACCENT=[0.56, 0.2, 0.15, 1]
TEXTURE="clapboard"
ANCHOR=(-110.5676102, 43.7647971)
WKB="010300000001000000050000009a023ee452a45bc090ce0a56e6e145409f2f078b54a45bc0788c3c5ae6e14540bd8dcd8e54a45bc06284f068e3e14540b86004e852a45bc07ac6be64e3e145409a023ee452a45bc090ce0a56e6e14540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

U=4.05; V=4.95; RIDGE=7.4
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    s.B.c=s.T(0,0)
    # Log massing to a lower eave; steep plank gable roof (ridge N-S,
    # rise 4.4 m over the 8.1 m span, clearly exceeding wall height as
    # in the photos), red plank gable ends.
    s.prism([(-U,-V),(U,-V),(U,V),(-U,V)],0,EAVE,mat="wall")
    s.roof_gable(-U,U,-V,V,EAVE,RIDGE,axis="v",over=0.35,gable="accent")
    # Large OPEN hay hood: roof planes extended 1.7 m beyond the south
    # gable peak, no infill, carried on diagonal struts down to the
    # gable wall (photo 1), ridge cap bar along the projection.
    for sx in (-1,1):
        s.B.roof_quad("roof",(s.T(sx*(U+0.3),-V-1.7),EAVE+0.55),
                      (s.T(sx*(U+0.3),-V+0.3),EAVE),
                      (s.T(0,-V+0.3),RIDGE),(s.T(0,-V-1.7),RIDGE+0.15))
        # diagonal strut: stepped boxes from hood eave corner to wall
        for k in range(6):
            t=k/5; u=sx*3.15; v=-V-1.45+1.4*t; h=4.35-1.15*t
            s.box(u-0.08,u+0.08,v-0.08,v+0.08,h,h+0.18,"roof")
    s.box(-0.1,0.1,-V-1.75,-V+0.25,RIDGE+0.02,RIDGE+0.15,"roof")
    # South centred vertical-plank door with milled trim + braces.
    s.box(-0.62,0.62,-V-0.12,-V+0.02,0.05,2.3,"roof")
    for du in (-0.4,0,0.4):
        s.box(du-0.025,du+0.025,-V-0.16,-V-0.12,0.05,2.3,"trim")
    s.box(-0.62,0.62,-V-0.18,-V-0.12,0.35,0.52,"accent")
    s.box(-0.62,0.62,-V-0.18,-V-0.12,1.9,2.07,"accent")
    for du in (-0.78,0.78):
        s.box(du-0.09,du+0.09,-V-0.1,-V+0.02,0,2.45,"trim")
    s.box(-0.87,0.87,-V-0.1,-V+0.02,2.3,2.48,"trim")
    # East window: small six-light fixed sash (2 vertical + 1 horizontal
    # muntin = six lights). West window: unglazed dark opening, no
    # muntins, one diagonal loose board -- differentiated per text.
    s.win(((2.8,-V),(2.1,-V)),0.5,0.7,1.35,2.2,"rect",mat="roof")
    for du in (-0.12,0.12):
        s.box(2.45+du-0.03,2.45+du+0.03,-V-0.22,-V-0.14,1.35,2.2,"trim")
    s.box(2.1,2.8,-V-0.22,-V-0.14,1.74,1.82,"trim")
    s.box(-2.8,-2.1,-V-0.06,-V+0.02,1.35,2.2,"roof")  # unglazed recess
    for du in (-2.88,-2.02):
        s.box(du-0.07,du+0.07,-V-0.1,-V+0.02,1.28,2.27,"trim")
    s.box(-2.95,-1.95,-V-0.1,-V+0.02,2.2,2.34,"trim")
    for k in range(5):  # diagonal board across the opening
        u=-2.72+k*0.14; h=1.42+k*0.14
        s.box(u-0.09,u+0.09,-V-0.14,-V-0.06,h,h+0.16,"trim")
    # Substantial bottom-hinged hay door: legible red plank panel proud
    # of the gable, vertical plank joints, pale frame, heavy hinge bar
    # at its foot, centred beneath the hood.
    s.box(-1.0,1.0,-V-0.2,-V-0.02,3.25,5.85,"trim")
    for du in (-0.66,-0.33,0,0.33,0.66):
        s.box(du-0.035,du+0.035,-V-0.26,-V-0.19,3.25,5.85,"roof")
    for du in (-1.12,1.12):
        s.box(du-0.09,du+0.09,-V-0.16,-V-0.02,3.15,5.97,"accent")
    s.box(-1.21,1.21,-V-0.16,-V-0.02,5.85,6.03,"accent")
    s.box(-1.15,1.15,-V-0.3,-V-0.14,3.05,3.3,"roof")  # hinge bar
    # North double-leaf door, half-height loft door, exterior ladder.
    s.box(-0.92,0.92,V-0.02,V+0.12,0.05,2.4,"roof")
    s.box(-0.05,0.05,V+0.1,V+0.18,0.05,2.4,"accent")
    for du in (-0.46,0.46):
        s.box(du-0.035,du+0.035,V+0.1,V+0.17,0.05,2.4,"accent")
    s.box(-0.52,0.52,V-0.02,V+0.12,3.55,5.05,"trim")
    for du in (-0.26,0,0.26):
        s.box(du-0.03,du+0.03,V+0.1,V+0.17,3.55,5.05,"roof")
    for du in (0.85,1.35):
        s.box(du-0.06,du+0.06,V+0.14,V+0.26,0,3.6,"roof")
    for k in range(9):
        s.box(0.85,1.35,V+0.14,V+0.24,0.35+k*0.4,0.44+k*0.4,"roof")
    # Materials: ten log courses to the eave (daubing lines), enlarged
    # alternating corner log ends, subdued red-gable plank joints,
    # stone piers.
    for k in range(1,10):
        s.band(-U,U,-V,V,0.3*k,0.3*k+0.06,mat="roof",off=0.035)
    for sx in (-1,1):
        for sy in (-1,1):
            for k in range(10):
                hh=0.12+k*0.3
                if k%2: s.box(sx*U-0.17,sx*U+0.17,sy*V-0.48,sy*V+0.48,hh,hh+0.24,"wall")
                else: s.box(sx*U-0.48,sx*U+0.48,sy*V-0.17,sy*V+0.17,hh,hh+0.24,"wall")
    for sy in (-1,1):
        for i in range(-4,5):
            u=i*1.1; top=RIDGE-(abs(u)/U)*(RIDGE-EAVE)-0.08
            if top>EAVE+0.3 and abs(u)>1.15:
                s.box(u-0.02,u+0.02,sy*V-0.03,sy*V+0.03,EAVE,top,"roof")
    for u in (-3.6,0,3.6):
        for v in (-4.6,4.6):
            s.box(u-0.35,u+0.35,v-0.3,v+0.3,-0.02,0.34,"trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "No documented dimensions; 8.2x10.0 m outline, eave 3.0 m ridge 7.4 m estimated from photos (1.5 story, steep roof); provisional match, stage 5 pending re-judge (see README).")

if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5 pending re-judge; provisional match"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")

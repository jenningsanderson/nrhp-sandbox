#!/usr/bin/env python3
"""Upper Granite Canyon Patrol Cabin, Moose (98001043) -- stage-5 fix.
Evidence: NPS nomination Section 7 + continuation and Photos (cache
2026-12-31; south front, west/shed side, interiors), re-viewed for
stage 5. One-story log patrol cabin (1935, CCC/NPS Rustic), nearly
square plan, small centred north shed addition; ~14-inch saddle-
notched logs, chopper-cut ends extending 18-24 in beyond notching,
mortar daubing with pole stops, rolled roofing, wide 20-inch eaves,
exposed purlin ends, flush pole rafter ends, metal stove pipe LOW in
west slope. South board-and-batten double door offset east, granite
stoop, NFS sign atop door; west centred two-light window with bear
bars; north shed dark board-and-batten, three-quarter door; east blank.
Stage-4 judge (mean 2.90, footprint 3.0): plan read as one long
rectangle with illegible shed, log scale too fine, front features
illegible, stove pipe too high, walls too dark. Stage-5 fixes: main
cabin shortened toward square inside the preserved outline with a
distinct smaller centred north shed volume (remaining north outline
left unbuilt, no invented mass), seven
massive log courses with 0.55 m corner-end projection and pale
daubing, wider eaves, enlarged purlin/rafter ends and sign, larger
bear-bar window, stove pipe lowered to the west eave slope, weathered
grey-brown logs. FOOTPRINTS/anchor preserved exactly.
No arguments; writes candidate.gltf and rounds/stage-5.gltf
(byte-identical); rounds/stage-1..3 preserved. Stage 5 pending
re-judge, publishable false. No generator/photo textures/Mapillary.
"""
FOOTPRINTS=[{'gersId': 'ee15cfd0-0d5e-44e1-a930-234f1cbf2dcc', 'version': 1, 'outline': [[-110.897763, 43.6136725], [-110.8978401, 43.6136808], [-110.8978605, 43.6135812], [-110.8977835, 43.6135729], [-110.897763, 43.6136725]]}]
import sys
from pathlib import Path
REF="98001043"; NAME="Upper Granite Canyon Patrol Cabin"
GERS="ee15cfd0-0d5e-44e1-a930-234f1cbf2dcc"
ANG=-8.3; EAVE=2.9; TOTAL=4.85
WALL=[0.62, 0.53, 0.42, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.34, 0.23, 0.15, 1]
TEXTURE="clapboard"
ANCHOR=(-110.8978118, 43.6136269)
WKB="01030000000100000005000000c423f1f274b95bc02ffa0ad28cce454064a2523676b95bc07017ab178dce4540b1f7e28b76b95bc060b829d489ce4540dcd8ec4875b95bc01f9b898e89ce4540c423f1f274b95bc02ffa0ad28cce4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

U=3.16; VS=-5.55; VN=1.35; VA=4.35; RIDGE=4.85
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    s.B.c=s.T(0,-1.2)
    # Main cabin 6.3 wide x 6.9 long (toward the documented nearly-
    # square plan) at the south of the preserved 6.3x11.1 m outline;
    # distinct smaller centred north shed (3.4 wide x 3.0 deep, lower);
    # low log-sill platform traces the remaining north outline only.
    s.prism([(-U,VS),(U,VS),(U,VN),(-U,VN)],0,EAVE,mat="wall")
    s.roof_gable(-U,U,VS,VN,EAVE,RIDGE,axis="v",over=0.72,gable="wall")
    s.prism([(-1.7,VN),(1.7,VN),(1.7,VA),(-1.7,VA)],0,2.25,mat="accent")
    s.roof_shed_v(-1.7,1.7,VN-0.05,VA,2.72,2.3,over=0.34,mat="roof")
    # South double-leaf board-and-batten door offset east, granite
    # stoop, enlarged NFS sign board with abstract dark lettering bars.
    s.box(0.35,1.9,VS-0.12,VS+0.02,0.05,2.18,"accent")
    for du in (0.62,1.12,1.62):
        s.box(du-0.06,du+0.06,VS-0.19,VS-0.11,0.05,2.18,"roof")
    for du in (0.16,2.09):
        s.box(du-0.11,du+0.11,VS-0.12,VS+0.02,0,2.32,"trim")
    s.box(-0.05,2.3,VS-0.2,VS-0.06,2.42,2.86,"trim")  # sign board
    for i,du in enumerate((0.25,0.65,1.05,1.45,1.85)):
        s.box(du-0.13,du+0.13,VS-0.27,VS-0.19,2.55,2.74,"accent")
    s.box(0.15,2.1,VS-0.95,VS-0.05,-0.02,0.18,"trim")  # granite stoop
    # West centred two-light window, enlarged, thick bear bars proud.
    s.win(((-U,-2.85),(-U,-1.35)),0.5,1.35,1.15,2.2,"rect",mat="roof")
    s.box(-U-0.12,-U+0.02,-3.02,-2.86,1.05,2.3,"trim")
    s.box(-U-0.12,-U+0.02,-1.34,-1.18,1.05,2.3,"trim")
    for v in (-2.72,-2.42,-2.12,-1.82,-1.52):
        s.box(-U-0.24,-U-0.1,v-0.05,v+0.05,1.08,2.27,"accent")
    s.box(-U-0.24,-U-0.1,-2.9,-1.3,1.62,1.74,"accent")
    # North shed three-quarter door with battens.
    s.box(-0.5,0.5,VA-0.02,VA+0.12,0.05,1.8,"accent")
    for du in (-0.25,0,0.25):
        s.box(du-0.05,du+0.05,VA+0.1,VA+0.18,0.05,1.8,"roof")
    for du in (-0.62,0.62):
        s.box(du-0.08,du+0.08,VA-0.02,VA+0.12,0,1.92,"trim")
    s.box(-0.7,0.7,VA-0.02,VA+0.12,1.8,1.94,"trim")
    # Stove pipe LOW in the west slope: elbow out of the slope near the
    # eave, then a short vertical stack, larger radius.
    s.cyl(-2.6,-3.62,0.15,2.9,4.3,mat="accent",seg=10)
    s.cyl(-2.6,-3.62,0.2,4.22,4.36,mat="roof",seg=10)
    # Exposed chopper-cut purlin ends on the south gable, enlarged and
    # projecting well beyond the wall under the wide eave.
    for u in (-2.5,-1.25,0,1.25,2.5):
        hh=RIDGE-(abs(u)/U)*(RIDGE-EAVE)-0.38
        s.box(u-0.15,u+0.15,VS-1.0,VS-0.02,hh,hh+0.28,"wall")
    # Flush pole rafter ends along both eaves, enlarged.
    for sx in (-1,1):
        for k in range(6):
            v=VS+0.75+k*1.18
            s.box(min(sx*U,sx*(U+0.78)),max(sx*U,sx*(U+0.78)),
                  v-0.09,v+0.09,EAVE-0.2,EAVE-0.02,"wall")
    # Seven massive log courses: pale mortar-daubing bands between
    # courses, corner ends projecting 0.55 m (18-24 in documented).
    for k in range(1,7):
        s.band(-U,U,VS,VN,0.42*k-0.05,0.42*k+0.05,mat="trim",off=0.04)
    for sx in (-1,1):
        for sy,vv in ((-1,VS),(1,VN)):
            for k in range(7):
                hh=0.1+k*0.42
                if k%2: s.box(sx*U-0.19,sx*U+0.19,vv-0.55,vv+0.55,hh,hh+0.32,"wall")
                else: s.box(sx*U-0.55,sx*U+0.55,vv-0.19,vv+0.19,hh,hh+0.32,"wall")
    # Gable log coursing lines (south log gable, not a plain triangle).
    for hh in (3.3,3.72,4.14):
        w=U*(RIDGE-hh)/(RIDGE-EAVE)
        s.box(-w,w,VS-0.06,VS+0.03,hh,hh+0.09,"trim")
    # Shed board-and-batten strips, north and side faces.
    for i in range(-4,5):
        s.box(i*0.4-0.06,i*0.4+0.06,VA-0.02,VA+0.1,0,2.25,"roof")
    for sx in (-1,1):
        for k in range(7):
            v=VN+0.3+k*0.42
            s.box(sx*1.7-0.06,sx*1.7+0.06,v-0.06,v+0.06,0,2.25,"roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "No documented dimensions; 6.3x11.1 m outline in cabin frame, main cabin toward square + centred north shed inside it, eave 2.9 m ridge 4.85 m estimated from photos; stage 5 pending re-judge (see README).")

if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5 pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")

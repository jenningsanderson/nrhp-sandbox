#!/usr/bin/env python3
"""Amoretti, Welty, Helmer & Co Bank, 111 W. Ramshorn St., Dubois (100004423).
Evidence read/seen: NPS nomination Section 7 (digitized Text, cached in shared
Wyoming NPS cache 2026-12-30) + 7 nomination photos embedded in Text PDF
pp.17-23, viewed (Photos PDF itself is a not-digitized placeholder).
1912-13 one-story local red-sandstone bank, documented ~23x40 ft, flat roof
low parapet, north facade cut/dressed stone in regular courses with three
projecting narrow courses + random ashlar above, canted 45-degree NE entrance
bay with wood door/transom (boarded), large arched north window with stone
voussoirs/keystone (boarded, historic leaded transom), rough quarried stone
other elevations, east three rectangular windows + short rear chimney, west
abuts Welty's General Store. Named footprint 7.0x11.4 m = documented size;
outline omits cant, modelled from Section 7. Anchor = footprint ring
vertex-mean, never NRHP point. No arguments; writes candidate.gltf beside
itself. No generic generator, no photo textures. Status pending-judge."""
FOOTPRINTS=[{'gersId': 'aa2438b1-bdbe-4026-b589-2c6fb0f1acfa', 'version': 1, 'outline': [[-109.6334153, 43.5336038], [-109.6335026, 43.5336049], [-109.6335051, 43.5335019], [-109.6334178, 43.5335008], [-109.6334153, 43.5336038]]}]
import math, sys
from pathlib import Path
REF="100004423"; NAME="Amoretti, Welty, Helmer & Co Bank"
GERS="aa2438b1-bdbe-4026-b589-2c6fb0f1acfa"
ANG=0; EAVE=4.35; TOTAL=5.0
WALL=[0.52,0.30,0.22,1]; ROOF=[0.34,0.32,0.30,1]; ACCENT=[0.23,0.19,0.15,1]; TEXTURE="ashlar"
ANCHOR=(-109.6334602,43.53355285)
WKB="010300000001000000050000004e9253e089685bc0bb021b214dc44540953b7d4e8b685bc0203e552a4dc445405996f9588b685bc04b6d4eca49c4454013edcfea89685bc0e63114c149c445404e9253e089685bc0bb021b214dc44540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# local u east / v north; footprint u -3.5..3.5, v -5.7..5.7 (23x37 ft)
U0,U1,V0,V1=-3.5,3.5,-5.7,5.7
# canted NE entrance bay cut into rectangle corner (Section 7 / photos)
OUTLINE=[(1.55,V1),(U0,V1),(U0,V0),(U1,V0),(U1,3.75)]

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 1 massing: canted-corner stone prism, flat membrane roof, parapet
    s.prism(OUTLINE,0,3.72,mat="wall")
    s.prism([(1.45,5.45),(U0+0.25,5.45),(U0+0.25,V0+0.25),(U1-0.25,V0+0.25),(U1-0.25,3.65)],3.72,3.86,mat="roof",cap="roof")
    s.seg((U0,V1),(1.55,V1),3.72,4.35,"wall")          # north parapet
    s.seg((1.55,V1),(U1,3.75),3.72,4.22,"wall")        # cant parapet
    s.seg((U1,3.75),(U1,V0),3.72,3.95,"wall")          # east parapet, stepped down
    s.seg((U1,V0),(U0,V0),3.72,3.88,"wall")
    s.seg((U0,V0),(U0,V1),3.72,4.05,"wall")            # west party side
    if stage>=2:
        # Stage 2 openings/features
        north=((U0,V1),(1.55,V1))
        s.win(north,0.38,1.65,0.85,3.15,"arch")        # arched window, keystone
        cant=((1.55,V1),(U1,3.75))
        s.win(cant,0.5,1.05,0.25,2.45,"door")          # NE entrance + transom
        s.steps(cant,0.5,w=1.5,top=0.25,n=2)
        east=((U1,3.75),(U1,V0))
        for t in (0.22,0.5,0.78):                      # east three windows
            s.win(east,t,0.95,1.05,2.75,"rect")
        south=((U1,V0),(U0,V0))
        s.win(south,0.68,1.0,0.2,2.35,"door")          # rear door (photo 4)
        s.win(south,0.28,0.95,1.1,2.6,"rect")
        s.chimney(U1-0.55,V0+0.75,3.8,5.0,w=0.75)      # short rear chimney
    if stage>=3:
        # Stage 3 materials/refinement: projecting courses, ashlar parapet
        # band, coping, boarded-window tone is accent, stone sills via trim
        for h in (3.28,3.46,3.64):
            s.seg((U0,V1),(1.55,V1),h,h+0.11,"trim",off=0.09)
            s.seg((1.55,V1),(U1,3.75),h,h+0.11,"trim",off=0.09)
        s.seg((U0,V1),(1.55,V1),4.28,4.42,"trim",off=0.07)   # north coping
        s.seg((1.55,V1),(U1,3.75),4.15,4.29,"trim",off=0.07)
        s.seg((U1,3.75),(U1,V0),3.88,4.0,"trim",off=0.06)
        # regular-course banding on dressed north facade
        for h in (0.75,1.5,2.25,3.0):
            s.seg((U0,V1),(1.55,V1),h,h+0.05,"trim",off=0.035)
        # rough-stone base course, soil-raised grade (Section 7)
        s.band(U0,U1,V0,V1,0.0,0.42,mat="trim",off=0.05)
    return s

EXTRAS={"held":True,"heldReason":"named footprint, cant omitted from outline; pending-judge"}
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Parapet/chimney heights photo-estimated; plan documented 23x40 ft; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,extras=EXTRAS))

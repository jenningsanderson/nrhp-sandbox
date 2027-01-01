#!/usr/bin/env python3
""" Echols, Brig. Gen. John, House (Elmwood & 2nd St. N., Union).
Evidence: Section7+photo: c.1845 two-story brick, nearly square 44.5x52ft, five-bay front, medium hip roof, trabeated doorways above/below one-story entrance portico, transom/sidelights, deep eaves scroll brackets, limestone foundation, 11.5ft ceilings, rear 1-story kitchen/pantry width of house + frame servants house (not modelled). Footprint 404m2 L/complex incl rear - flag merged; model main+rear kitchen ell.
MATCH: Top candidate score 90.0, dist 0.0m, area 404.8m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: merged rear ell/servants trace.
Frame u at 2 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Held pending independent judge (no self-judge)."""
import math, sys
from pathlib import Path
REF="85001415"; NAME='Echols, Brig. Gen. John, House'; GERS="94fabeb8-b87d-4dd7-99c8-8fbf2881ca3d"
ANG=2; EAVE=7.6; TOTAL=10.2
WALL=[0.58, 0.32, 0.26, 1]; ROOF=[0.38, 0.39, 0.4, 1]; ACCENT=[0.18, 0.22, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-80.54196002307692, 37.59263437692307)
FOOTPRINTS=[
 {'gersId': '94fabeb8-b87d-4dd7-99c8-8fbf2881ca3d', 'version': 4, 'outline': [[-80.541928, 37.5925582], [-80.5418328, 37.5925603], [-80.5418353, 37.5926275], [-80.5419451, 37.592625], [-80.5419475, 37.5926895], [-80.541914, 37.5926903], [-80.5419157, 37.5927391], [-80.5419921, 37.5927374], [-80.5419903, 37.5926864], [-80.5421645, 37.5926825], [-80.5421594, 37.5925436], [-80.5419276, 37.5925489], [-80.541928, 37.5925582]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000005932c7f2ae2254c002fd74f2d8cb42409bf97a63ad2254c038b41204d9cb42406054f76dad2254c0e99ac937dbcb42408f2e803aaf2254c060e5d022dbcb424089299144af2254c05f97e13fddcb4240a7cf0eb8ae2254c006949746ddcb4240182c30bfae2254c0bec7f4dfdecb42402f0ca2ffaf2254c0db0eb2d1decb4240f34f15f8af2254c05964e025ddcb42405723bbd2b22254c0ad342905ddcb4240040e57bdb22254c020bafb77d8cb42402fb319f1ae2254c0f06371a4d8cb42405932c7f2ae2254c002fd74f2d8cb4240",-80.54196002307692,37.59263437692307)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing ---
    s.walls(-9.26,10.1,-7.86,6.85,0,7.6)
    s.roof_hip(-9.26,10.1,-7.86,6.85,7.6,10.2,inset=4.71,over=0.35)
    s.walls(-6.95,8.66,6.85,10.85,0,3.6)
    s.roof_shed_v(-6.95,8.66,6.85,10.85,4.4,3.6,over=0.3)
    s.box(-4.9,5.74,-10.26,-7.86,0,0.35,mat='trim')  # porch deck
    s.box(-5.1,5.94,-10.26,-7.66,4.0,4.35,mat='trim')  # portico entablature
    # --- openings/features ---
    W(((10.1,-7.86),(-9.26,-7.86)),[0.1, 0.3, 0.7, 0.9],1.05,1.0,3.8)  # front bays story 1
    W(((-9.26,6.85),(10.1,6.85)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.8)  # rear bays
    W(((10.1,6.85),(10.1,-7.86)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.8)  # side bays
    W(((-9.26,-7.86),(-9.26,6.85)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.8)  # side bays
    W(((10.1,-7.86),(-9.26,-7.86)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.6,7.0)  # front bays story 2
    W(((-9.26,6.85),(10.1,6.85)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,7.0)  # rear bays
    W(((10.1,6.85),(10.1,-7.86)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,7.0)  # side bays
    W(((-9.26,-7.86),(-9.26,6.85)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,7.0)  # side bays
    W(((8.66,6.85),(-6.95,6.85)),[0.25,0.5,0.75],0.95,1.1,3.1)  # secondary volume front
    W(((8.66,10.85),(8.66,6.85)),[0.3,0.7],0.95,1.1,3.1)
    W(((10.1,-7.86),(-9.26,-7.86)),[0.5],1.7,0.25,2.7,'door')  # main entrance
    s.column(-4.9,-10.01,0.35,4.0,r=0.14,mat='trim')  # porch/portico column
    s.column(-1.35,-10.01,0.35,4.0,r=0.14,mat='trim')  # porch/portico column
    s.column(2.19,-10.01,0.35,4.0,r=0.14,mat='trim')  # porch/portico column
    s.column(5.74,-10.01,0.35,4.0,r=0.14,mat='trim')  # porch/portico column
    s.steps(((5.74,-10.26),(-4.9,-10.26)),0.5,w=2.2,top=0.35,n=3)
    s.chimney(-5.79,-0.71,7.4,10.6,w=0.85,mat='wall')
    s.chimney(6.63,-0.71,7.4,10.6,w=0.85,mat='wall')
    # --- materials/refinement ---
    s.band(-9.26,10.1,-7.86,6.85,7.18,7.6,mat='trim',off=0.07)  # cornice/eave band
    s.band(-9.26,10.1,-7.86,6.85,0,0.85,mat='trim',off=0.05)  # foundation/watertable
    s.band(-6.95,8.66,6.85,10.85,3.18,3.6,mat='trim',off=0.07)  # cornice/eave band
    s.band(-6.95,8.66,6.85,10.85,0,0.85,mat='trim',off=0.05)  # foundation/watertable
    s.brackets(((-9.26,-7.98),(10.1,-7.98)),7.55,n=10)  # dentils/brackets
    s.band(-9.26,10.1,-7.86,6.85,4.2,4.48,mat='trim',off=0.05)  # floor band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories 11.5ft ceilings + medium hip.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

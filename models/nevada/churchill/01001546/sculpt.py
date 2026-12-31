#!/usr/bin/env python3
"""Churchill County Jail (10 W Williams Ave., Fallon).
Evidence: Churchill County Jail (1906, Ben Leon), 10 W Williams Ave, Fallon. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed (exterior pp.1-2). Two-story granite stone jail, approx 46x28 ft, primary facade south, hipped roof flaring at eaves, composition shingle, stone walls ~20 in, porch cover on two square stone columns, south facade two large 39x71 in double-hung windows flanking door + two smaller above, barred/screened 29x118 in cell windows east (3) and west (2), stone lintels/sills, north facade no windows, east sheriff's door, one surviving chimney (of two), steel corner braces post-1954. Courthouse/municipal buildings adjacent are separate, NOT modelled.
MATCH: Chosen 119953e0 (176 m2, 4.2 m, score 35.8, margin 5.9 over named Fallon Municipal Court 86279f04 rejected by name/use; Fallon Fire Department 2e98605d rejected by name). Footprint 10.5x18.3 m incl. south porch notch, larger than stated 46x28 ft cell block; model rooted in footprint extents, flagged oversize. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01001546"; NAME="Churchill County Jail"; GERS="119953e0-d119-404d-bb56-baefab8dd5e6"
ANG=0; EAVE=6.4; TOTAL=8.2
WALL=[0.62, 0.58, 0.52, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.2, 0.2, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-118.77755456666667, 39.475130633333336)
FOOTPRINTS=[
 {'gersId': '119953e0-d119-404d-bb56-baefab8dd5e6', 'version': 2, 'outline': [[-118.7776055, 39.4752336], [-118.7776093, 39.4750908], [-118.7775664, 39.4750901], [-118.7775669, 39.4750694], [-118.7774918, 39.4750682], [-118.7774875, 39.4752317], [-118.7776055, 39.4752336]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000025ecdb49c4b15dc0edfa6074d4bc43403024cc59c4b15dc0b3507cc6cfbc4340fb9ddca5c3b15dc0a2139dc0cfbc4340ef7cf5a7c3b15dc0492af812cfbc4340207af76cc2b15dc04f2fe708cfbc43402063ee5ac2b15dc0e1c27064d4bc434025ecdb49c4b15dc0edfa6074d4bc4340",-118.77755456666667,39.475130633333336)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-4.7,4.7,-6.8,10.1,0,0.45,mat='trim')
    s.walls(-4.25,4.25,-4.4,9.6,0.45,6.4)  # documented 46x28 ft block (14.0x8.5 m)
    s.roof_hip(-4.25,4.25,-4.4,9.6,6.4,8.2,3.2,over=0.75)  # flared eaves
    s.roof_hip(-4.25,4.25,-4.4,9.6,5.95,6.55,2.6,over=0.95)  # eave flare skirt
    # stage-5: open south porch on two square stone columns (no solid sides)
    s.roof_hip(-3.2,3.2,-6.9,-4.4,3.3,3.95,0.9,over=0.35); s.box(-3.2,3.2,-6.9,-4.4,0.2,0.47,mat='trim')
    s.box(-2.85,-2.25,-6.7,-6.1,0.45,3.3,mat='wall'); s.box(2.25,2.85,-6.7,-6.1,0.45,3.3,mat='wall')  # square stone columns
    W((-4.25,-4.4),(4.25,-4.4),[0.5],1.15,0.5,2.9,'door')
    W((-4.25,-4.4),(4.25,-4.4),[0.16,0.84],1.0,1.0,2.85); W((-4.25,-4.4),(4.25,-4.4),[0.3,0.7],0.85,4.3,5.7)
    W((4.25,-4.4),(4.25,9.6),[0.3,0.55,0.8],0.74,1.2,4.2)  # exactly 3 barred cell windows E
    W((4.25,-4.4),(4.25,9.6),[0.1],1.05,0.5,2.9,'door')  # sheriff's east door
    W((-4.25,9.6),(-4.25,-4.4),[0.4,0.68],0.74,1.2,4.2)  # exactly 2 barred cell windows W; north wall blank
    s.band(-4.25,4.25,-4.4,9.6,6.05,6.4,mat='trim',off=0.08)
    s.chimney(0.5,7.5,7.4,8.7,0.75,mat='wall')
    s.steps(((-3.2,-6.9),(3.2,-6.9)),0.5,w=1.8,top=0.45,n=3)
    for u,v in ((-4.25,-4.4),(4.25,-4.4),(-4.25,9.6),(4.25,9.6)): s.box(u-0.09,u+0.09,v-0.09,v+0.09,5.2,6.4,mat='accent')  # steel corner braces
    # stage-5: stone lintels/sills + bars on cell windows, ashlar courses
    for v in (-0.2,3.3,6.8):
        s.box(4.25,4.42,v-0.55,v+0.55,4.2,4.45,mat='trim'); s.box(4.25,4.42,v-0.55,v+0.55,0.95,1.2,mat='trim')
        for dv in (-0.22,0,0.22): s.box(4.3,4.38,v+dv-0.035,v+dv+0.035,1.2,4.2,mat='accent')
    for v in (0.04,3.96):
        s.box(-4.42,-4.25,v-0.55,v+0.55,4.2,4.45,mat='trim'); s.box(-4.42,-4.25,v-0.55,v+0.55,0.95,1.2,mat='trim')
        for dv in (-0.22,0,0.22): s.box(-4.38,-4.3,v+dv-0.035,v+dv+0.035,1.2,4.2,mat='accent')
    for h in (1.7,2.9,4.1,5.3): s.band(-4.25,4.25,-4.4,9.6,h,h+0.12,mat='trim',off=0.04)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4/ridge 8.2 m from Photo 1 proportion + two-story stone form; Overture height 5.19 m noted, below two-story eave, not used as total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

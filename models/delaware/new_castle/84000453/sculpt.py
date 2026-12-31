#!/usr/bin/env python3
"""Public School No. 19 (801 S. Harrison St., Wilmington).
Evidence: NPS Text Section 7 + Photos viewed. 1881 Italianate two-story brick (common bond) Greek-cross plan, east/west arms shorter; low hipped centre roof ending in gabled pediments on three facades, modern shingle; east facade three bays, segmental-arch windows with stone sills/hoodmoulds, paired central windows, stone 1881 plaque, dentilled pediment with bracketed returns and louvered arch window; basement segmental windows with grills, brick water table (Photos 1-2, Sanborn plans).
MATCH: Top candidate exact name, score 44.8, dist 20.2 m, area 472.5 m2; cruciform footprint matches Greek-cross description. Anchor = footprint ring vertex-mean, unverified.
Frame u at -39.5 deg from east, v 90 deg CCW. No procedural generator;
explicit dimensions from evidence above. Uncertainties: Arm dimensions regularised from footprint; unseen west/south fenestration follows documented rhythm; entrance position from Photo 2 north wing."""
import math, sys
from pathlib import Path
REF="84000453"; NAME='Public School No. 19'; GERS="d556aee5-422d-4e71-bf73-25a45f4e479b"
ANG=-39.5; EAVE=8.6; TOTAL=10.2
WALL=[0.5, 0.29, 0.23, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.15, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-75.56861155833333, 39.737438175)
FOOTPRINTS=[
 {'gersId': 'd556aee5-422d-4e71-bf73-25a45f4e479b', 'version': 2, 'outline': [[-75.5687117, 39.737525], [-75.5687607, 39.7374554], [-75.568707, 39.7374306], [-75.5687499, 39.7373646], [-75.5686098, 39.7373084], [-75.5685695, 39.73736], [-75.5685079, 39.7373394], [-75.5684495, 39.7374286], [-75.5685139, 39.7374533], [-75.5684762, 39.7375108], [-75.5686212, 39.737575], [-75.5686614, 39.737507], [-75.5687117, 39.737525]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000009016c2c565e452c0bf7d1d3867de43400170479366e452c01aa144f064de434067800bb265e452c0eb083b2064de43409c06fb6566e452c0331d95f661de4340d9cb5b1a64e452c07688241f60de43403200547163e452c075b0fecf61de43402181f56e62e452c0b186302361de43405dfb027a61e452c04a11740f64de434092f41f8862e452c0e4e9a6de64de43407be3ffe961e452c03139ffc066de4340fc732c4a64e452c071ac8bdb68de4340d8dfc8f264e452c019c91ea166de43409016c2c565e452c0bf7d1d3867de4340",-75.56861155833333,39.737438175)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-5.5,5.5,-13,13,0,8.6)   # north-south bar of Greek cross
    s.walls(-12.5,13.5,-5.5,5.5,0,8.6)  # east-west bar, east arm longer in footprint
    # stage-5: low hipped centre roof (two overlapping low hips over the cross
    # arms), ending in shallow gabled pediments on E/N/S only; west arm has
    # bracketed cornice, no pediment (Text). No steep arm gables.
    s.roof_hip(-5.5,5.5,-13,13,8.6,10.2,inset=5.0,over=0.35)
    s.roof_hip(-12.5,13.5,-5.5,5.5,8.6,10.2,inset=5.0,over=0.35)
    s.roof_gable(12.6,13.5,-5.5,5.5,8.6,9.9,axis="u",over=0.3)   # east pediment
    s.roof_gable(-5.5,5.5,12.1,13,8.6,9.9,axis="v",over=0.3)    # north pediment
    s.roof_gable(-5.5,5.5,-13,-12.1,8.6,9.9,axis="v",over=0.3)  # south pediment
def openings(s):
    # east facade (u=13.5): outer bays + paired centre, two floors
    for v in (-3.6,3.6):
        for h0,h1 in ((1.9,4.1),(5.4,7.6)): s.win(((13.5,v-1),(13.5,v+1)),0.5,1.1,h0,h1,"arch")
    for v in (-0.8,0.8):
        for h0,h1 in ((1.9,4.1),(5.4,7.6)): s.win(((13.5,v-0.6),(13.5,v+0.6)),0.5,0.8,h0,h1,"arch")
    s.win(((13.5,-0.7),(13.5,0.7)),0.5,0.7,8.85,9.55,"arch")  # pediment louver
    for u_end,sgn in ((-12.5,-1),):
        for v in (-3.6,0,3.6):
            for h0,h1 in ((1.9,4.1),(5.4,7.6)): s.win(((u_end,v-1),(u_end,v+1)),0.5,1.1,h0,h1,"arch")
    for v_end in (-13,13):
        for u in (-3.6,0,3.6):
            for h0,h1 in ((1.9,4.1),(5.4,7.6)): s.win(((u-1,v_end),(u+1,v_end)),0.5,1.1,h0,h1,"arch")
    for v in (-5.5,5.5):
        for u in (-10,-8,8,10.5):
            for h0,h1 in ((1.9,4.1),(5.4,7.6)): s.win(((u-1,v),(u+1,v)),0.5,1.0,h0,h1,"arch")
    for u in (-5.5,5.5):
        for v in (-10.5,-8,8,10.5):
            for h0,h1 in ((1.9,4.1),(5.4,7.6)): s.win(((u,v-1),(u,v+1)),0.5,1.0,h0,h1,"arch")
    s.win(((7,5.5),(9,5.5)),0.5,1.2,0.2,2.8,"door")  # north-wing entrance, Photo 2
    for v in (-3.6,0,3.6): s.win(((13.5,v-0.7),(13.5,v+0.7)),0.5,0.9,0.35,1.15,"arch")  # basement
def refine(s):
    s.band(-5.5,5.5,-13,13,1.25,1.5,mat="trim",off=0.08)  # water table
    s.band(-12.5,13.5,-5.5,5.5,8.25,8.6,mat="trim",off=0.12)  # bracketed cornice line
    s.band(-5.5,5.5,-13,13,8.25,8.6,mat="trim",off=0.12)
    s.win(((13.5,-1),(13.5,1)),0.5,1.6,4.55,5.25,mat="trim")  # 1881 plaque flush between floors
    s.brackets(((13.5,-5.5),(13.5,5.5)),8.6,n=8)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two stories over basement: eave 8.6 m, low hipped centre 10.2 m, shallow pediments 9.9 m (stage-5) from Photos 1-2; Overture height 8.74 m corroborates eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Nevada State Printing Office (101 S. Fall St., Carson City).
Evidence: Nevada State Printing Office, 101 S Fall. NPS Text Section 7 (McKee 1972) + Photos viewed. About 68x72 ft, roughly L-shaped, two stories, rock-faced sandstone ashlar (27 one-foot courses to frieze), segmental-arched doorways/windows with dressed voussoirs/keystone/trim, glazed transoms + double doors, 1/1 double-hung, gabled roof each wing, moulded wooden cornice returning at gable corners, paired ornamental brackets + moulded frieze panels.
MATCH: Top score 90, point-in-footprint, but footprint 4588 m2 / 51x123 m is merged state complex (merged flag). Model is the 68x72 ft L building only, centred offset toward NRHP point (E 5 m, S 11 m from anchor); placement provisional.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78003212"; NAME="Nevada State Printing Office"; GERS="4d7f68c5-54ca-43fa-a0cd-1c887301cc84"
ANG=0; EAVE=8.6; TOTAL=11.2
WALL=[0.7, 0.58, 0.44, 1]; ROOF=[0.42, 0.39, 0.36, 1]; ACCENT=[0.26, 0.22, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-119.76494257692308,39.163766153846154)
FOOTPRINTS=[
 {'gersId': '4d7f68c5-54ca-43fa-a0cd-1c887301cc84', 'version': 2, 'outline': [[-119.764632, 39.163655], [-119.764631, 39.16447], [-119.765207, 39.164471], [-119.765208, 39.164137], [-119.76513, 39.164137], [-119.76513, 39.164038], [-119.765053, 39.164038], [-119.765053, 39.163931], [-119.764974, 39.163931], [-119.764974, 39.163849], [-119.764897, 39.163849], [-119.764898, 39.163757], [-119.765136, 39.163757], [-119.765137, 39.163647], [-119.76511, 39.163647], [-119.76511, 39.16355], [-119.764978, 39.16355], [-119.764978, 39.163653], [-119.764823, 39.163652], [-119.764823, 39.163513], [-119.764938, 39.163513], [-119.764939, 39.163356], [-119.764756, 39.163356], [-119.764756, 39.163404], [-119.764618, 39.163404], [-119.764618, 39.163655], [-119.764632, 39.163655]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001b000000685e0ebbeff05dc0d769a4a5f29443407fa0dcb6eff05dc029965b5a0d954340e6eac726f9f05dc0f911bf620d954340cea8f92af9f05dc02288f3700295434010ccd1e3f7f05dc02288f3700295434010ccd1e3f7f05dc08fa67a32ff9443403aaddba0f6f05dc08fa67a32ff9443403aaddba0f6f05dc079e6e5b0fb94434094128255f5f05dc079e6e5b0fb94434094128255f5f05dc0bc3d0801f9944340bff38b12f4f05dc0bc3d0801f9944340a7b1bd16f4f05dc0dbbe47fdf5944340813ffcfcf7f05dc0dbbe47fdf594434069fd2d01f8f05dc0548b8862f2944340edf5ee8ff7f05dc0548b8862f2944340edf5ee8ff7f05dc062a1d634ef944340350a4966f5f05dc062a1d634ef944340350a4966f5f05dc03672dd94f2944340a20e2bdcf2f05dc066f6798cf2944340a20e2bdcf2f05dc045bc75feed944340ee5d83bef4f05dc045bc75feed944340d61bb5c2f4f05dc07dcd72d9e8944340de5a26c3f1f05dc07dcd72d9e8944340de5a26c3f1f05dc08e041a6cea944340b5fb5580eff05dc08e041a6cea944340b5fb5580eff05dc0d769a4a5f2944340685e0ebbeff05dc0d769a4a5f2944340",-119.76494257692308,39.163766153846154)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Round 1: footprint lock + massing
    s.box(-5.5,15.5,-22.5,-11.5,0,0.5,mat='trim')
    s.walls(-5,15,-22,-12,0.5,8.6)  # E-W wing of L (68 ft)
    s.walls(-5,5,-22,0,0.5,8.6)  # N-S wing of L (72 ft overall)
    s.roof_gable(-5,15,-22,-12,8.6,11.2,axis='u',over=0.5)
    s.roof_gable(-5,5,-22,0,8.6,11.2,axis='v',over=0.5)
    # Round 2: openings / identity features
    W((-4,-22),(14,-22),[0.18,0.42,0.66,0.88],1.2,1.4,4.2,'arch'); W((-4,-22),(14,-22),[0.18,0.42,0.66,0.88],1.2,5.2,7.9,'arch')
    W((-4,-22),(14,-22),[0.3],1.8,0.6,3.9,'door')
    W((15,-21),(15,-13),[0.3,0.7],1.2,1.4,4.2,'arch'); W((15,-21),(15,-13),[0.3,0.7],1.2,5.2,7.9,'arch')
    W((5,-11),(5,-1),[0.2,0.5,0.8],1.2,1.4,4.2,'arch'); W((5,-11),(5,-1),[0.2,0.5,0.8],1.2,5.2,7.9,'arch')
    W((-4,0),(4,0),[0.25,0.5,0.75],1.2,1.4,4.2,'arch'); W((-4,0),(4,0),[0.25,0.5,0.75],1.2,5.2,7.9,'arch')
    W((-5,0),(-5,-22),[0.15,0.4,0.65,0.9],1.2,1.4,4.2,'arch'); W((-5,0),(-5,-22),[0.15,0.4,0.65,0.9],1.2,5.2,7.9,'arch')
    s.steps(((-4,-22),(14,-22)),0.3,w=3.0,top=0.5,n=3)
    # Round 3: materials / refinement (candidate, pending judge)
    s.band(-5,15,-22,-12,8.05,8.6,mat='trim',off=0.16); s.band(-5,5,-22,0,8.05,8.6,mat='trim',off=0.16)
    s.brackets(((-5,-22.4),(15,-22.4)),8.05,n=14); s.brackets(((5.4,-12),(5.4,0)),8.05,n=9)
    s.chimney(0,-17,10.4,12.0,0.9,mat='accent')
    # Stage 5: gable oculi, dressed trim bands, paired brackets/frieze panels
    s.win(((15,-19),(15,-15)),0.5,1.25,9.15,10.4,'disc')  # E gable oculus
    s.win(((-2,0),(2,0)),0.5,1.25,9.15,10.4,'disc')  # N gable oculus
    s.win(((-5,-19),(-5,-15)),0.5,1.1,9.15,10.3,'disc')  # W gable oculus
    for p,q in (((-5,-22),(15,-22)),((15,-22),(15,-12)),((5,-12),(5,0)),((-5,0),(5,0)),((-5,0),(-5,-22))):
        s.seg(p,q,7.95,8.12,mat='trim',off=0.1); s.seg(p,q,4.28,4.45,mat='trim',off=0.09); s.seg(p,q,1.22,1.38,mat='trim',off=0.09)
    s.brackets(((-4.6,-22.45),(14.6,-22.45)),8.05,n=28)  # paired brackets (denser rhythm)
    for u in (-2,1,4,7,10,13): s.box(u-0.7,u+0.7,-22.32,-22.08,8.18,8.55,mat='trim')  # frieze panels S
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6 m = 27 courses + frieze; ridge 11.2 m gabled wings photo proportion; Overture 8.74 m matches eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

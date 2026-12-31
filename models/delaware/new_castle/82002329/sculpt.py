#!/usr/bin/env python3
"""Old Cann Mansion House (DE 71, Kirkwood).
Evidence: NPS Text + Photos viewed in cache-NC17. main block... two-and-a-half story, five-bay, double-pile... Adjoining the main facade to the south is a lower two-and-a-half single-pile wing... Flemish bond brickwork... dormers... moulded wooden cornice... gable roofed; main block standing seam sheet metal, wing corrugated metal... two-story balloon frame addition to the rear... rectangular bay on the north end... centrally located main doorway... four-light transom. Photos 1-5 viewed.
MATCH: Top candidate, exact name, 4.8 m. Footprint = 22.7x8.4 m facade block (main+wing) + 5.6x7.7 m rear frame ell at north end; split inferred from text/photos.
Frame u at 42.8 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Uncertainties: Main/wing split at u=-4.5 inferred; single-pile wing modelled 4.5 m deep and rear weatherboard ell placed opposite the SE facade per judge/Photo 4, so both depart from the L-shaped footprint protrusion on the SE; damaged south lean-to omitted; anchor unverified."""
import math, sys
from pathlib import Path
REF="82002329"; NAME='Old Cann Mansion House'; GERS="741ff1f1-6ff6-4482-830a-2effe07cba05"
ANG=42.8; EAVE=6.8; TOTAL=10.0
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.42, 0.44, 0.45, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.69250096666667, 39.5737974)
FOOTPRINTS=[
 {'gersId': '741ff1f1-6ff6-4482-830a-2effe07cba05', 'version': 2, 'outline': [[-75.692357, 39.573803], [-75.6924854, 39.5739093], [-75.6926795, 39.57377], [-75.6926124, 39.5737144], [-75.6924664, 39.5738192], [-75.6924051, 39.5737685], [-75.692357, 39.573803]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000070abc934fec52c060ac6f6072c94340477d48ae51ec52c0642f25dc75c9434004c765dc54ec52c085b69c4b71c9434076b3f5c253ec52c0449f34796fc943400c65975e51ec52c090e854e872c943405a057b5d50ec52c0cc7c073f71c94340070abc934fec52c060ac6f6072c94340",-75.69250096666667,39.5737974)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-4.5,9.45,-0.25,8.19,0,6.8)  # main block, NE portion
    s.roof_gable(-4.5,9.45,-0.25,8.19,6.8,9.6,axis="u",over=0.35)
    s.walls(-13.3,-4.5,-0.24,4.3,0,5.9)  # lower south wing, single-pile depth (4.5 m)
    s.roof_gable(-13.3,-4.5,-0.24,4.3,5.9,8.5,axis="u",over=0.35)
    # two-story balloon-frame ell on the REAR (v>8.19, opposite the SE facade),
    # weatherboard = pale trim material, distinct from Flemish-bond brick wall
    s.walls(3.85,9.45,8.19,15.88,0,5.6,mat="trim")
    s.roof_gable(3.85,9.45,8.19,15.88,5.6,8.0,axis="v",over=0.3,gable="trim")
def openings(s):
    # facade is v=-0.25 side (SE); main five bays + centre door
    for t in (0.12,0.31,0.69,0.88):
        s.win(((-4.5,-0.25),(9.45,-0.25)),t,0.9,3.9,5.9); s.win(((-4.5,-0.25),(9.45,-0.25)),t,0.9,1.0,3.0)
    s.win(((-4.5,-0.25),(9.45,-0.25)),0.5,0.9,3.9,5.9)
    s.win(((-4.5,-0.25),(9.45,-0.25)),0.5,1.15,0.1,2.9,"door")
    for t in (0.25,0.55,0.85):  # wing facade
        s.win(((-13.3,-0.24),(-4.5,-0.24)),t,0.85,3.5,5.2); s.win(((-13.3,-0.24),(-4.5,-0.24)),t,0.85,0.9,2.8)
    for t in (0.25,0.6):  # rear of main block, clear of the ell (u<3.85)
        s.win(((3.85,8.19),(-4.5,8.19)),t,0.85,3.7,5.7); s.win(((3.85,8.19),(-4.5,8.19)),t,0.85,1.0,3.0)
    for t in (0.3,0.7):  # rear of single-pile wing (Photo 2)
        s.win(((-4.5,4.3),(-13.3,4.3)),t,0.85,3.4,5.2); s.win(((-4.5,4.3),(-13.3,4.3)),t,0.85,0.9,2.8)
    s.win(((-13.3,4.3),(-13.3,-0.24)),0.5,0.85,3.4,5.2); s.win(((-13.3,4.3),(-13.3,-0.24)),0.5,0.85,0.9,2.8)
    # rear ell openings (Photo 4, ell facing northeast)
    for t in (0.3,0.7):
        s.win(((3.85,8.19),(3.85,15.88)),t,0.85,3.4,5.1)
    s.win(((3.85,8.19),(3.85,15.88)),0.5,1.0,0.1,2.5,"door")
    s.win(((9.45,15.88),(9.45,8.19)),0.5,0.85,3.4,5.1); s.win(((9.45,15.88),(9.45,8.19)),0.5,0.85,0.9,2.7)
    s.win(((3.85,15.88),(9.45,15.88)),0.5,0.85,3.4,5.1); s.win(((3.85,15.88),(9.45,15.88)),0.5,0.85,0.9,2.7)
def refine(s):
    for u in (-2.0,3.5): s.dormer(u,0.6,"S",6.55,w=1.05,h=1.35,depth=1.5)  # main dormers, facade slope
    for u in (-11.0,-7.5): s.dormer(u,0.6,"S",5.7,w=1.0,h=1.25,depth=1.4)  # wing dormers
    s.chimney(-12.4,2.03,7.0,9.0,0.85); s.chimney(-4.5,3.97,8.2,10.0,0.9); s.chimney(8.6,3.97,8.2,10.0,0.9)
    s.band(-4.5,9.45,-0.25,8.19,6.5,6.8,mat="trim",off=0.09)  # moulded cornice
    s.band(-13.3,-4.5,-0.24,4.3,5.65,5.9,mat="trim",off=0.08)
    s.band(-4.5,9.45,-0.25,8.19,0.35,0.65,mat="trim",off=0.07)  # water table, main
    s.band(-13.3,-4.5,-0.24,4.3,0.35,0.65,mat="trim",off=0.07)  # water table, wing
    # one-story rectangular bay, north end, cut-shingle (roof mat) Photo 5
    s.box(9.45,10.55,2.2,6.0,0,3.1,mat="roof"); s.box(9.35,10.65,2.1,6.1,3.1,3.35,mat="trim")
    s.win(((10.55,2.2),(10.55,6.0)),0.5,1.6,0.8,2.8)
    s.steps(((-4.5,-0.25),(9.45,-0.25)),0.5,w=1.8,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.8/ridge 9.6 m (2.5 story), wing eave 5.9, chimneys 10.0 m from Photo 1 proportions; Overture height 5.12 m is below ridge, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

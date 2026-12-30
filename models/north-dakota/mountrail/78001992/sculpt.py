#!/usr/bin/env python3
"""Mountrail County Courthouse (1914 Buechner & Orth), N Main St, Stanley.
Section 7 + Photos viewed: 2-story brick, octagonal galvanized-iron dome with
grille apertures, hooded oculi cardinal points, finial; raised basement Hebron
iron-spot brown brick, upper gray brick, Kettle River stone trim base/water
table/sills/lintels/pilaster caps, glass-block windows ex-1/1 sash, stone/brick
panels between floors; giant portico pair Doric stone columns coupled brick
columns, frieze legend (not lettered), dentiled modillioned cornice pediment
backed shaped gable antefix; gabled pavilions centred remaining elevations,
cornice continues parapet roof; front facade from SE in photo, rear/side NW
with tall chimney. W merged addition in footprint not modelled.
Match: point-in + name Mountrail Clerk-District Court, but merged/oversize; pavilion plan E core matches Buechner & Orth courthouse, dome centre inferred. Chosen 6d37d2ca-2472-45bf-8dca-7d1043feb4c0 v2 score 105.8 0.0m 3311.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; judge HELD). Stage-5 fix: grey-brown brick + wall factor, raised octagonal dome (drum+cone+oculi/grilles/finial), projected giant Doric portico with entablature/pediment, S/N pavilion gables; merged-footprint caveat unchanged."""
import sys
from pathlib import Path
REF="78001992"; NAME='Mountrail County Courthouse'; GERS="6d37d2ca-2472-45bf-8dca-7d1043feb4c0"
ANG=0; EAVE=11.4; TOTAL=19.9
WALL=[0.52, 0.4, 0.34, 1]; ROOF=[0.38, 0.42, 0.44, 1]; ACCENT=[0.74, 0.68, 0.58, 1]; TEXTURE="brick"
ANCHOR=(-102.39166251914894,48.32118150851064)
FOOTPRINTS=[
 {"gersId": "6d37d2ca-2472-45bf-8dca-7d1043feb4c0", "version": 2, "outline": [[-102.3916355, 48.3211165], [-102.3915585, 48.3211169], [-102.3915588, 48.3211349], [-102.3915074, 48.3211352], [-102.3915064, 48.3210477], [-102.391437, 48.321048], [-102.3914368, 48.3210325], [-102.391317, 48.3210331], [-102.3913171, 48.3210486], [-102.3912457, 48.321049], [-102.3912467, 48.3211365], [-102.391214, 48.3211367], [-102.3912149, 48.3212144], [-102.3912476, 48.3212142], [-102.3912486, 48.3213027], [-102.39132, 48.3213023], [-102.3913202, 48.3213156], [-102.3914401, 48.321315], [-102.3914399, 48.3213017], [-102.3915093, 48.3213014], [-102.3915083, 48.3212129], [-102.3915596, 48.3212127], [-102.39156, 48.3212407], [-102.3916029, 48.3212405], [-102.3916031, 48.3212626], [-102.3916371, 48.3212624], [-102.391638, 48.3213401], [-102.3916651, 48.32134], [-102.3916668, 48.321496], [-102.3920651, 48.321494], [-102.3920644, 48.3214362], [-102.392089, 48.3214361], [-102.3920884, 48.3213803], [-102.3922693, 48.3213794], [-102.3922677, 48.3212371], [-102.392308, 48.3212369], [-102.3923066, 48.3211131], [-102.3922663, 48.3211133], [-102.3922648, 48.3209873], [-102.3919685, 48.3209888], [-102.3919679, 48.3209424], [-102.3917742, 48.3209434], [-102.3917017, 48.3208956], [-102.3916166, 48.3209527], [-102.391661, 48.320982], [-102.3916618, 48.3210507], [-102.3916347, 48.3210508], [-102.3916355, 48.3211165]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000030000000f81c588e109959c05eda70581a29484022fe614b0f9959c0b1d8cb5b1a294840811da44c0f9959c0578dcaf21a29484016c90d750e9959c016cc4ef51a2948402e0bdc700e9959c05ffa4d1718294840705cc64d0d9959c01d39d21918294840db9cef4c0d9959c0003acc97172948409b5775560b9959c07db7d49c1729484065b7e0560b9959c09ab6da1e18294840d78c672b0a9959c0eeb4352218294840bf4a992f0a9959c0a58636001b29484031ef71a6099959c0ce05e4011b2948404e4d38aa099959c08c80af8d1d294840dda85f330a9959c06201028c1d294840c56691370a9959c0e94e66722029484053910a630b9959c096500b6f20294840e850e1630b9959c0e9d89cde20294840f3f5c65a0d9959c06c5b94d9202948405e36f0590d9959c019d3026a202948401ce5057d0e9959c05b947e67202948403427d4780e9959c0d3461a811d294840d41bff4f0f9959c0a9c76c7f1d294840fe9aac510f9959c073524e6a1e29484033219c05109959c04ad3a0681e294840c8e07206109959c0c63604221f2948409e190e95109959c09db756201f294840bc77d498109959c05a3222ac2129484003df7e0a119959c0c5724bab21294840743ba011119959c0bde5eac726294840ca993798179959c01cee23b72629484041fb4795179959c0116047d224294840c40776fc179959c07ca070d12429484006c9f1f9179959c0120a5bfd2229484063aeb1f01a9959c0d64dcef522294840bdb1fbe91a9959c085611b4c1e294840637d03931b9959c05ce26d4a1e2948405140248d1b9959c09968eb3b1a294840ab741ce41a9959c0c3e7983d1a294840cfd7d1dd1a9959c036f7a11c16294840fb230c03169959c0ef303729162948403ce58700169959c02bf3fba314294840a91a18d4129959c0fb6e5fac1429484068d201a4119959c014b7651b132948408764123f109959c00d0863fa1429484098874cf9109959c0664d2cf015294840eb85a7fc109959c0d06d783018294840a41efd8a109959c0652d4f3118294840f81c588e109959c05eda70581a294840",-102.39166251914894,48.32118150851064)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(4.4,30.8,-14.8,14.8,0,11.4)                 # historic core E portion
    s.box(4.2,31.0,-15.0,15.0,11.4,12.0,mat="trim")     # cornice/parapet
    s.box(5.2,30.0,-14.0,14.0,11.95,12.1,mat="roof")
    s.walls(30.8,33.2,-5.0,3.6,0,11.4)                  # E front pavilion/portico bay
    s.walls(11.5,25.6,-16.5,-14.8,0,11.4)               # S pavilion
    s.walls(11.3,25.4,14.8,16.5,0,11.4)                 # N pavilion (in footprint notch)
    s.walls(1.8,4.4,-7.2,8.9,0,11.4)                    # W pavilion stub at addition joint
    s.cyl(17.6,0.0,5.9,12.0,16.1,mat="wall",seg=8)      # octagonal dome drum, raised
    s.cone(17.6,0.0,6.3,16.1,19.1,mat="roof",seg=8)     # galvanized-iron dome

def identity(s):
    s.win(((33.2,-5.0),(33.2,3.6)),0.5,2.2,0.3,4.2,"door")   # front entrance E
    s.win(((33.2,-5.0),(33.2,3.6)),0.5,2.6,5.2,9.8)          # large window above entry
    for v in (-11,-7.5,6.5,10.5):                       # E facade bays
        for h0,h1 in ((1.4,3.8),(5.0,8.0),(8.8,10.8)):
            s.win(((30.8,-14.8),(30.8,14.8)),(v+14.8)/29.6,1.6,h0,h1)
    for u in (8,13,18,23,28):                           # S/N elevations
        for h0,h1 in ((5.0,8.0),(8.8,10.8)):
            s.win(((30.8,-14.8),(4.4,-14.8)),(30.8-u)/26.4,1.6,h0,h1)
            s.win(((4.4,14.8),(30.8,14.8)),(u-4.4)/26.4,1.6,h0,h1)
    for v in (-3.6,2.2):                                # giant portico Doric columns, projected
        s.column(34.7,v,0.4,10.9,r=0.5,mat="trim")
        s.box(33.2,34.1,v-0.55,v+0.55,0,4.8,mat="wall") # coupled brick columns
    s.box(30.8,35.3,-5.7,4.3,10.9,11.5,mat="trim")      # portico entablature/frieze
    s.roof_gable(30.8,35.3,-5.7,4.3,11.5,13.6,axis="u",over=0.3)  # pediment
    s.roof_gable(11.5,25.6,-17.0,-14.3,11.4,13.0,axis="v",over=0.3)  # S pavilion gable
    s.roof_gable(11.3,25.4,14.3,17.0,11.4,13.0,axis="v",over=0.3)    # N pavilion gable
    for a in (0,90,180,270):                            # dome oculi cardinal (approx E/W)
        pass
    s.win(((23.5,-2.9),(23.5,2.9)),0.5,1.5,13.2,14.9,"disc")   # hooded oculi E/W
    s.win(((11.7,2.9),(11.7,-2.9)),0.5,1.5,13.2,14.9,"disc")
    s.win(((14.7,5.9),(20.5,5.9)),0.5,1.5,13.2,14.9,"disc")    # oculi N/S
    s.win(((20.5,-5.9),(14.7,-5.9)),0.5,1.5,13.2,14.9,"disc")
    for _u,_v in ((23.2,0.0),(12.0,0.0),(17.6,5.6),(17.6,-5.6)):  # grille apertures
        s.box(_u-0.35,_u+0.35,_v-0.35,_v+0.35,14.9,15.8,mat="accent")

def finish(s):
    s.band(4.4,30.8,-14.8,14.8,3.9,4.3,mat="trim",off=0.09)   # water table
    s.band(4.4,30.8,-14.8,14.8,0,3.9,mat="accent",off=0.04)   # brown basement brick
    s.band(4.4,30.8,-14.8,14.8,10.85,11.4,mat="trim",off=0.1) # dentiled cornice
    s.cyl(17.6,0.0,0.55,19.1,19.75,mat="trim",seg=10)   # dome finial ball
    s.column(17.6,0.0,19.7,20.5,r=0.09,mat="accent")
    s.chimney(8.0,10.0,11.4,15.6,1.1,mat="wall")        # tall rear chimney (NW photo)
    s.steps(((33.2,-5.0),(33.2,3.6)),0.5,w=3.4,top=0.4,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Raised basement+2 stories cornice 11.4m/dome finial 17.8m from 1977 photos; Overture height 6.62m mean of merged complex.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Dauneport House (420 Old Kennett Rd., Wilmington).
Evidence: 1932-33 Colonial Revival Mount Vernon replica: 2.5-story white wide-
clapboard frame central main block (5 bays) with lower 2-story 3-bay wing
at each gable end (11 bays total, symmetrical NW+SE facades), two-story
piazza spanning main block on BOTH facades (six square columns + engaged
end columns, shed roof, heavy entablature; NW has 2nd-story deck with
Chinoiserie balustrade), large central cupola (c.1958) on side-gable
asphalt roof, three front-gable dormers per slope, interior brick end-wall
chimneys at main-block gable ends. Garage/pool/terraces not modelled.
MATCH: top candidate point-in-footprint score 90, 545.5 m2. ML footprint
is asymmetric (piazza/wing depths differ by side); model symmetrised
inside outline per Sec.7 symmetry - flagged. Long axis NE-SW (u).
Frame u at 55.3 deg from east; anchor = footprint ring vertex-mean,
never the NRHP point. Bespoke, no procedural generator."""
import math, sys
from pathlib import Path
REF="100008081"; NAME="Dauneport House"; GERS="edba9407-4409-4268-8732-b9d7b895550f"
ANG=55.3; EAVE=7.4; TOTAL=13.4
WALL=[0.93,0.92,0.88,1]; ROOF=[0.36,0.36,0.38,1]; ACCENT=[0.2,0.3,0.25,1]; TEXTURE="clapboard"
ANCHOR=(-75.621392775, 39.81017724166667)
FOOTPRINTS=[
 {'gersId': 'edba9407-4409-4268-8732-b9d7b895550f', 'version': 4, 'outline': [[-75.621244, 39.8102053], [-75.6212768, 39.8102226], [-75.6212116, 39.8102953], [-75.6213125, 39.8103486], [-75.6213739, 39.8102801], [-75.6214194, 39.8103041], [-75.6215534, 39.8101545], [-75.6214879, 39.8101199], [-75.6215518, 39.8100486], [-75.6214826, 39.810012], [-75.6214219, 39.8100797], [-75.6213775, 39.8100562], [-75.621244, 39.8102053]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d00000085b53176c2e752c0df45a9ceb4e74340de70c4ffc2e752c074bdc85fb5e7434055794ceec1e752c01fcda2c1b7e7434025068195c3e752c000aebf80b9e74340a1c50897c4e752c0c00c2142b7e743406506e055c5e752c049a8740bb8e74340ed6de987c7e752c0871a8524b3e7434006572f75c6e752c05d2b4602b2e7434047713381c7e752c0d6952aacafe743401d82f45ec6e752c00caf2479aee743402a615c60c5e752c0a6530db1b0e74340183e22a6c4e752c00576ebebafe7434085b53176c2e752c0df45a9ceb4e74340",-75.621392775,39.81017724166667)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-10,10,-4.9,4.9,0,7.4)                          # central main block
    s.roof_gable(-10,10,-4.9,4.9,7.4,10.6,axis="u",over=0.4)
    for a,b in ((10,19.2),(-19.2,-10)):                     # lower lateral wings
        s.walls(a,b,-4.4,4.4,0,6.2); s.roof_gable(a,b,-4.4,4.4,6.2,8.8,axis="u",over=0.38)
    for sgn in (1,-1):                                      # two-story piazzas, both facades
        v0,v1=(4.9,8.05) if sgn>0 else (-8.05,-4.9)
        s.box(-10,10,min(v0,v1),max(v0,v1),0,0.35,mat="trim")
        if sgn>0: s.roof_shed_v(-10,10,4.9,8.25,7.65,6.95,over=0.15)
        else: s.roof_shed_v(-10,10,-8.25,-4.9,6.95,7.65,over=0.15)
        for u in (-8.6,-5.15,-1.72,1.72,5.15,8.6): s.column(u,sgn*7.8,0.35,6.85,0.23)
    s.box(-10,10,4.9,8.05,3.62,3.86,mat="trim")             # NW second-story deck
def openings(s):
    for v in (4.9,-4.9):
        for u in (-8,-4,4,8):
            s.win(((u-0.55,v),(u+0.55,v)),0.5,1.05,0.95,3.05,mat="roof")
            s.win(((u-0.55,v),(u+0.55,v)),0.5,1.05,4.25,6.35,mat="roof")
        s.win(((-0.75,v),(0.75,v)),0.5,1.45,0.35,3.15,"door")   # central entries
        s.win(((-0.55,v),(0.55,v)),0.5,1.05,4.25,6.5,mat="roof") # center 2nd (arched transom NW)
        for cu in (13.1,16.1,-13.1,-16.1,18.6,-18.6):
            s.win(((cu-0.5,v*0.9),(cu+0.5,v*0.9)),0.5,0.95,0.95,2.95,mat="roof")
            s.win(((cu-0.5,v*0.9),(cu+0.5,v*0.9)),0.5,0.9,3.85,5.55,mat="roof")
    for u in (19.2,-19.2):                                  # wing end elevations, 3 bays
        for v in (-2.8,0,2.8):
            s.win(((u,v-0.5),(u,v+0.5)),0.5,0.95,0.95,2.95,mat="roof")
            s.win(((u,v-0.5),(u,v+0.5)),0.5,0.9,3.85,5.55,mat="roof")
    for u in (-6,0,6):
        s.dormer(u,-4.35,"S",7.55,w=1.15,h=1.45,depth=1.7)  # SE dormers
        s.dormer(u,4.35,"N",7.55,w=1.15,h=1.45,depth=1.7)   # NW dormers
def refine(s):
    s.band(-10,10,-4.9,4.9,7.12,7.42,mat="trim",off=0.12)   # main cornice
    for a,b in ((10,19.2),(-19.2,-10)): s.band(a,b,-4.4,4.4,5.95,6.22,mat="trim",off=0.1)
    for sgn in (1,-1): s.box(-10.1,10.1,sgn*7.8-0.28,sgn*7.8+0.28,6.5,6.95,mat="trim")  # entablature
    s.rail(((-9.8,7.95),(9.8,7.95)),3.86,4.85,n=25)         # NW deck balustrade
    for u in (-9.55,9.55): s.chimney(u,0,7.0,11.35,1.05,mat="roof")  # brick end chimneys (grey mat)
    s.cyl(0,0,1.75,10.35,11.15,mat="trim",seg=8)            # central cupola
    s.walls(-1.35,1.35,-1.35,1.35,11.15,12.4,mat="trim")
    for seg in (((-1.35,-1.35),(1.35,-1.35)),((1.35,1.35),(-1.35,1.35)),((-1.35,1.35),(-1.35,-1.35)),((1.35,-1.35),(1.35,1.35))):
        s.win(seg,0.5,0.85,11.4,12.2,mat="roof")
    s.pyramid(0,0,1.85,1.85,12.4,13.4,mat="roof")
    s.cyl(0,0,0.09,13.4,13.75,mat="trim")

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"2.5-story main block eave 7.4 m, ridge 10.6, central cupola to 13.4 m from Sec.7 (11-bay Mount Vernon replica); Overture height 4.46 m not credible for 2.5 stories, not used.",photo_credit="NRHP nomination form (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

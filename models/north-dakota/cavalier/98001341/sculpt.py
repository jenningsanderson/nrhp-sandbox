#!/usr/bin/env python3
"""Roxy Theatre (1936), 714 Third St, Langdon.
Evidence read/viewed: Section 7 + Photos PDF pp.1-6 (1997): high narrow
Commercial/Streamlined Moderne, site 25ft N-S x 140ft E-W, building-to-land
100%, west side of Third (Main) St, both side walls shared with neighbours;
concrete walls faced brick, asphalt wood roof sloping east to west, two
brick chimneys (north neighbour's, south Roxy's), two metal turrets/vents
from front connected to air exchange, three steel-frame windows above
marquee (centre boarded); bold Streamlined Moderne marquee by Bartl Bros,
curved over-sidewalk canopy repainted red/yellow/white, neon + bulbs,
'ROXY' letters (lettering not modelled, sign board only); entry windowed
swinging doors under marquee, ticket window north side; main floor lobby/
foyer/107ft seating/12ft stage, balcony/projection second floor front.
Match: named 'Roxy Theatre' footprint 315.9m2, 42.9x7.4m = 140x25ft site,
0.7m from point; unnamed point-in duplicate 276m2 rejected for named
full-site outline. Anchor = ring vertex-mean. Frame u east (front +u),
v north; marquee extends east over sidewalk beyond footprint.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate,
stage-5 fix round addressing the independent judge's largest discrepancy
(no stage-4; re-judge pending). This script builds the final stage-5 model."""
import math, sys
from pathlib import Path
REF="98001341"; NAME='Roxy Theatre'; GERS="55134d95-cd96-4aa8-b41c-5801e977c522"
ANG=0; EAVE=9.8; TOTAL=11.2
WALL=[0.72, 0.58, 0.44, 1]; ROOF=[0.28, 0.26, 0.24, 1]; ACCENT=[0.65, 0.15, 0.12, 1]; TEXTURE="brick"
ANCHOR=(-98.36876525000001,48.759690983333336)
FOOTPRINTS=[
 {"gersId": "55134d95-cd96-4aa8-b41c-5801e977c522", "version": 1, "outline": [[-98.3690017, 48.7596576], [-98.3688369, 48.7596578], [-98.3684175, 48.7596583], [-98.3684177, 48.7597245], [-98.3689159, 48.7597239], [-98.3690018, 48.7597238], [-98.3690017, 48.7596576]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000c76a4eb99d9758c03414d2753c614840b7c315069b9758c05e937f773c6148408b71fe26949758c04651b17b3c6148401f31d527949758c027bc04a73e6148405d5e6f519c9758c0aa3efca13e61484092cab9b99d9758c0167f25a13e614840c76a4eb99d9758c03414d2753c614840",-98.36876525000001,48.759690983333336)
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)

def massing(s):
    s.walls(-17.4,18,-3.7,3.7,0,8.6)                   # auditorium block, shared side walls
    s.roof_shed_u(-17.4,18,-3.7,3.7,8.0,9.0,over=0.25)  # asphalt roof sloping E-W
    s.walls(18,25.5,-3.7,3.7,0,9.8)                    # front/lobby-balcony block
    s.box(17.8,25.7,-3.9,3.9,9.8,10.15,mat="wall")     # front parapet
    s.box(18,25.5,-3.7,3.7,9.5,9.8,mat="roof")         # dark flat front roof inside parapet
    # curved Streamlined Moderne marquee: stepped canopy narrowing/rising eastward, no top slab
    s.box(25.5,26.6,-3.9,3.9,3.6,5.05,mat="accent")
    s.box(26.6,27.6,-3.72,3.72,3.78,4.98,mat="accent")
    s.box(27.6,28.4,-3.42,3.42,3.98,4.92,mat="accent")
    s.box(28.4,28.64,-3.42,3.42,3.9,5.4,mat="trim")    # front fascia sign band (ROXY letters not modelled)
    s.box(28.62,28.72,-3.42,3.42,5.02,5.4,mat="accent")  # fascia stripe
def identity(s):
    for v in (-2.2,0,2.2):                             # three dark steel windows above marquee
        s.win(((25.5,3.7),(25.5,-3.7)),(3.7-v)/7.4,1.05,6.6,8.9,mat="roof")
    s.box(25.52,25.7,-0.65,0.65,6.6,8.9,mat="trim")    # centre window boarded
    s.win(((25.5,3.7),(25.5,-3.7)),0.5,2.4,0.15,3.4,"door")  # swinging entry doors
    s.box(25.5,26.9,2.15,3.62,0,3.55,mat="trim")       # ticket booth under marquee, north side
    s.box(26.88,27.02,2.4,3.4,1.05,2.75,mat="roof")    # ticket booth glazing
    s.win(((25.5,3.7),(25.5,-3.7)),(3.7-2.7)/7.4,1.0,1.1,2.7,mat="roof")  # ticket window, north
    for v in (-2.2,2.2):                               # rear (west) small windows/door
        s.win(((-17.4,-3.7),(-17.4,3.7)),(v+3.7)/7.4,0.9,5.2,7.2)
    s.win(((-17.4,-3.7),(-17.4,3.7)),0.5,1.2,0.15,2.7,"door")
    # long side walls are blank shared party walls: no side windows (text + rear photo)
def finish(s):
    for i in range(11):                                # bulb rows along fascia top/bottom
        v=-3.0+i*0.6
        s.box(28.62,28.76,v-0.09,v+0.09,4.02,4.2,mat="trim")
        s.box(28.62,28.76,v-0.09,v+0.09,4.72,4.9,mat="trim")
    s.box(25.5,28.4,-3.95,-3.78,4.55,4.85,mat="trim"); s.box(25.5,28.4,3.78,3.95,4.55,4.85,mat="trim")  # side fascia stripes
    s.chimney(20.5,-2.9,9.6,11.0,0.88,mat="wall")      # south brick chimney (Roxy)
    s.chimney(20.5,2.9,9.6,11.0,0.88,mat="wall")       # north brick chimney (neighbour, in outline)
    for v in (-2.4,2.4):                               # metal air-exchange turret vents behind parapet
        s.cyl(23.8,v,0.42,9.8,10.6,mat="roof",seg=10)
        s.cone(23.8,v,0.58,10.6,11.05,mat="roof",seg=10)
    s.band(18,25.5,-3.7,3.7,9.35,9.85,mat="trim",off=0.08)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Front block parapet 9.8m, auditorium walls 8.6m sloping asphalt roof, vents/chimneys to 10.6m from Section 7 (25x140ft site, 100% coverage) + 1997 photos; no Overture height.',photo_credit='NRHP nomination Photos PDF (Carol Hart, 1997)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Tofthagen Library Museum (91001467), 116 W. B Ave., Lakota.
Evidence read/viewed 2026-12-30: 1927 red brick Prairie School/classical library, flat/asphalt roof, concrete basement slightly exposed, soldier-course sill, bold corbeled dentil cornice, shallow projecting central entry bay, single door + transom, concrete tablet above, solid brick railings + four steps, four grouped 1-over-1 sash in each front wing with brick label molding, large arched east window with corbeled hood, west smoke stack/fireplace. Section 7 + Photos read/viewed 2026-12-30; front facade south, east arched window visible.
Match: certain by name/address convergence: Overture name 'Lakota City Library', 16.7m from NRHP point, 128.6m2; same GERS rejected for Episcopal Church (its GIS point is erroneous). Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='91001467'; NAME='Tofthagen Library Museum'; GERS='94e3c3a3-b7c1-42bd-b967-3acca2b5389f'
ANG=-6; EAVE=4.6; TOTAL=5.1
WALL=[0.58, 0.24, 0.18, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.18, 0.2, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-98.3451006,48.0417616)
FOOTPRINTS=[
 {"gersId": '94e3c3a3-b7c1-42bd-b967-3acca2b5389f', "version": 1, "outline": [[-98.3449949, 48.0417933], [-98.3451947, 48.0418068], [-98.3452063, 48.0417299], [-98.3450065, 48.0417164], [-98.3449949, 48.0417933]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000005b327d65149658c091589c7b5905484029d082ab179658c00e60dbec59054840e2372adc179658c0f7e1c56757054840139a2496149658c07ada86f6560548405b327d65149658c091589c7b59054840',-98.3451006,48.0417616)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1))
SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def make():
    return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat="roof")
    s.walls(CU-1.7,CU+1.7,V0-0.55,V0+0.25,0,4.85)  # projecting central entry bay, south front

def identity(s):
    s.win(((CU-1.7,V0-0.55),(CU+1.7,V0-0.55)),0.5,1.15,0.55,3.1,"door")
    for du in (-5.9,-4.55,-3.2,3.2,4.55,5.9):
        s.win(SEG_S,(CU+du-U0)/WD,0.95,1.45,3.65)
    s.win(SEG_E,0.5,2.0,1.2,3.9,"arch")  # large arched east window
    for t in (0.25,0.5,0.75): s.win(SEG_N,t,0.95,1.45,3.65)
    s.win(SEG_W,0.5,0.95,1.45,3.65)

def finish(s):
    s.band(U0,U1,V0,V1,4.18,4.62,mat="trim",off=0.1)  # corbeled dentil cornice
    s.band(U0,U1,V0,V1,1.28,1.45,mat="trim",off=0.06)  # soldier-course sill
    s.band(U0,U1,V0,V1,0.0,0.55,mat="trim",off=0.05)  # concrete basement
    s.box(CU-1.05,CU+1.05,V0-0.68,V0-0.5,3.55,4.25,mat="trim")  # concrete tablet
    s.chimney(U0+0.75,CV,4.4,6.3,0.75,mat="wall")  # west smoke stack
    s.box(CU-2.25,CU-1.85,V0-1.75,V0-0.45,0,1.05,mat="wall")  # brick railings
    s.box(CU+1.85,CU+2.25,V0-1.75,V0-0.45,0,1.05,mat="wall")
    s.steps(SEG_S,0.5,w=2.2,top=0.55,n=4)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m single-story library over exposed basement; parapet total 5.1m from photos.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

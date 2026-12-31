#!/usr/bin/env python3
"""Ransom County Courthouse (85002988), Fifth Ave. W, Lisbon.
Evidence: Three stories under flat roof, 60x100ft, five bays; outer front bays smaller/set back, central entrance bay with boldly fluted pilasters, lined spandrels, patterned lintel, RANSOM COUNTY COURT HOUSE frieze; granite base, Bedford stone exterior over hollow tile. Section 7 + Photos read/viewed 2026-12-30.
Match: certain: point-in-footprint, name-sim 0.98 'Ransom County Court House', score 114.5; 29.4x16.5m vs nomination 100x60ft. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='85002988'; NAME='Ransom County Courthouse'; GERS='f51a9cad-b065-4a77-9f43-f150b261b96c'
ANG=0; EAVE=11.5; TOTAL=12.2
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='ashlar'
ANCHOR=(-97.68478246, 46.44211932)
FOOTPRINTS=[
 {"gersId": 'f51a9cad-b065-4a77-9f43-f150b261b96c', "version": 3, "outline": [[-97.6846289, 46.4420598], [-97.6846294, 46.4422093], [-97.6850128, 46.4422086], [-97.6850123, 46.4420591], [-97.6846289, 46.4420598]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000060d9bbf5d06b58c02bf05f6a9538474054b8d4f7d06b58c058be78509a384740d955ed3fd76b58c04681994a9a384740e576d43dd76b58c019b380649538474060d9bbf5d06b58c02bf05f6a95384740',-97.68478246,46.44211932)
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
    s.walls(CU-3.2,CU+3.2,V0-0.55,V0+0.3,0,EAVE)

def identity(s):
    for h0,h1 in ((1.2,3.4),(4.7,6.9),(8.2,10.4)):
        for du in (-11,-7.5,7.5,11): s.win(SEG_S,(CU+du-U0)/WD,1.15,h0,h1)
        for t in (0.2,0.4,0.6,0.8): s.win(SEG_E,t,1.1,h0,h1); s.win(SEG_W,t,1.1,h0,h1)
    s.win(((CU-3.2,V0-0.55),(CU+3.2,V0-0.55)),0.5,2.0,0.4,3.4,"door")
    for h0,h1 in ((4.7,6.9),(8.2,10.4)): s.win(((CU-3.2,V0-0.55),(CU+3.2,V0-0.55)),0.5,1.6,h0,h1)

def finish(s):
    s.band(U0,U1,V0,V1,0,0.9,mat="accent",off=0.07)
    s.band(U0,U1,V0,V1,10.9,11.5,mat="trim",off=0.1)
    for du in (-2.7,2.7): s.column(CU+du,V0-0.75,0.4,11.0,r=0.32)
    s.box(CU-4.5,CU+4.5,V0-0.7,V0-0.45,10.55,11.35,mat="trim")  # frieze tablet
    s.steps(SEG_S,0.5,w=3.4,top=0.45,n=3)
    # stage-5 fix: fluted pilasters, frieze tablet, patterned lintel, entrance steps
    for du in (-3.05,-2.35,2.35,3.05): s.column(CU+du,V0-0.78,0.4,11.0,r=0.17)  # fluting beside pilasters
    for du in (-2.7,2.7):
        s.box(CU+du-0.55,CU+du+0.55,V0-1.05,V0-0.35,10.55,11.15,mat="trim")  # capitals
        s.box(CU+du-0.55,CU+du+0.55,V0-1.05,V0-0.35,0.35,0.95,mat="trim")  # bases
    s.box(CU-3.9,CU+3.9,V0-0.78,V0-0.5,10.72,11.22,mat="accent")  # frieze lettering field (not modelled text)
    for i in range(9): s.box(CU-3.2+i*0.8-0.16,CU-3.2+i*0.8+0.16,V0-0.86,V0-0.62,10.88,11.08,mat="trim")
    for i in range(7): s.box(CU-2.4+i*0.8-0.24,CU-2.4+i*0.8+0.24,V0-0.85,V0-0.5,3.55,3.95,mat="trim")  # patterned lintel blocks
    for du in (-9.25,9.25): s.box(CU+du-0.35,CU+du+0.35,V0-0.18,V0+0.15,0.9,10.9,mat="trim")  # set-back bay piers
    for h in (3.65,7.15): s.box(U0+1.5,U1-1.5,V0-0.16,V0+0.05,h,h+0.42,mat="trim")  # lined spandrels
    s.steps(SEG_S,0.5,w=4.4,top=0.55,n=4)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.5m three stories; parapet total 12.2m; Overture height 6.6 rejected as partial.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""St. Mary's Catholic Church (77001017), 4th St. and 3rd Ave., Medora.
Evidence: 24x50ft 1-story yellow-brick church, common bond, brick foundation, 3-course water table; open wooden belfry straddling facade end of gabled roof, corner posts, pyramidal roof with cross, wood shingles, broad fascia; four 6/6 lancet-arch windows each side, cornerstone right of door, rear chimney, small sacristy. Section 7 + Photos read/viewed 2026-12-30.
Match: certain by name: name-sim 1.00 'St. Mary's Catholic Church', score 57.8, 132.3m2 vs nomination 24x50ft; heritage-center footprint at point rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='77001017'; NAME="St. Mary's Catholic Church"; GERS='50382ff0-c74b-4377-b684-70c753bb7c85'
ANG=0; EAVE=4.4; TOTAL=10.2
WALL=[0.78, 0.62, 0.38, 1]; ROOF=[0.35, 0.3, 0.26, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE='brick'
ANCHOR=(-103.5226787, 46.91456372)
FOOTPRINTS=[
 {"gersId": '50382ff0-c74b-4377-b684-70c753bb7c85', "version": 3, "outline": [[-103.5225901, 46.9145358], [-103.5225905, 46.9146063], [-103.5228116, 46.9146056], [-103.5228112, 46.9145351], [-103.5225901, 46.9145358]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000a82dbf1d72e159c0b70254820f754740d2ac6c1f72e159c0989bb9d1117547400bfec8be75e159c0865edacb11754740e27e1bbd75e159c0a5c5747c0f754740a82dbf1d72e159c0b70254820f754740',-103.5226787,46.91456372)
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
    s.roof_gable(U0,U1,V0,V1,EAVE,7.4,axis="u")

def identity(s):
    s.win(SEG_W,0.5,1.5,0.3,2.9,"arch")
    for t in (0.2,0.4,0.6,0.8): s.win(SEG_S,t,1.0,1.2,3.6,"gothic"); s.win(SEG_N,t,1.0,1.2,3.6,"gothic")
    s.win(SEG_E,0.5,0.9,1.6,3.2,"gothic")

def finish(s):
    s.walls(U0+0.4,U0+2.6,CV-1.1,CV+1.1,6.2,8.4,mat="trim")
    s.pyramid(U0+1.5,CV,1.45,1.45,8.4,9.8)
    s.box(U0+1.42,U0+1.58,CV-0.08,CV+0.08,9.8,10.55,mat="trim")
    s.box(U0+1.25,U0+1.75,CV-0.06,CV+0.06,10.15,10.3,mat="trim")
    s.chimney(U1-0.7,CV,6.6,8.2,0.7)
    s.band(U0,U1,V0,V1,0,0.55,mat="accent",off=0.06)
    s.steps(SEG_W,0.5,w=2.0,top=0.3,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m; gable ridge 7.4m; belfry/cross total 10.2m.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

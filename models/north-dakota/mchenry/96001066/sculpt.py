#!/usr/bin/env python3
"""Sevareid, Alfred and Clara, House (96001066), 405 2nd St., W, Velva.
Evidence: 1.5-story wood-frame Craftsman bungalow, basically rectangular, front-gabled low-pitch roof, shed dormers south and north, curved rafter ends, 5in clapboard painted red with white trim, central brick chimney, enclosed rear porch, east front gable with enclosed sunporch and band of four 9/1 windows in second story, carved rosettes, south three-window bay, sandstone basement. Section 7 + Photos read/viewed 2026-12-30.
Match: held assumptive nearest: 180.3m2 16.6x10.8m footprint 12.9m from point; bungalow-with-sunporch scale converges. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='96001066'; NAME='Sevareid, Alfred and Clara, House'; GERS='8f9b9ac3-6369-4c98-af06-eaf0d414f594'
ANG=-14; EAVE=3.8; TOTAL=6.9
WALL=[0.55, 0.2, 0.16, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.94, 0.92, 0.88, 1]; TEXTURE='clapboard'
ANCHOR=(-100.93143996, 48.06152794)
FOOTPRINTS=[
 {"gersId": '8f9b9ac3-6369-4c98-af06-eaf0d414f594', "version": 1, "outline": [[-100.931339, 48.061551], [-100.9315554, 48.0615878], [-100.9315914, 48.0614934], [-100.931375, 48.0614565], [-100.931339, 48.061551]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000519fe40e9b3b59c09f0436e7e0074840615a8a9a9e3b59c0926ae91be2074840080f89319f3b59c0bef50604df074840f853e3a59b3b59c035d07ccedd074840519fe40e9b3b59c09f0436e7e0074840',-100.93143996,48.06152794)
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
    s.walls(U0,U1-3.0,V0,V1,0,EAVE)
    s.roof_gable(U0,U1-3.0,V0,V1,EAVE,TOTAL,axis="u")
    s.walls(U1-3.0,U1,V0+0.7,V1-0.7,0,2.9)
    s.roof_shed_u(U1-3.0,U1,V0+0.7,V1-0.7,2.9,3.5)

def identity(s):
    for t in (0.18,0.38,0.58,0.78): s.win(SEG_E,t,1.35,0.75,2.55)
    for du in (-1.8,-0.6,0.6,1.8): s.win(((U1-3.0,V0),(U1-3.0,V1)),(CV+du-V0)/DP,0.95,4.15,5.75)
    for t in (0.25,0.55,0.82): s.win(SEG_S,t,1.05,0.95,2.7); s.win(SEG_N,t,1.05,0.95,2.7)
    s.win(SEG_S,0.08,1.2,0.25,2.45,"door")

def finish(s):
    s.box(CU-3.4,CU+1.6,V0-0.75,V0+0.15,2.75,3.0,mat="roof")  # south bay roof
    s.walls(CU-3.2,CU+1.4,V0-0.7,V0+0.1,0,2.75)
    s.chimney(CU,CV,5.9,7.5,0.8,mat="accent")
    s.band(U0,U1,V0,V1,0,0.55,mat="accent",off=0.05)
    # stage-5 fix: clean shed dormers, sunporch 4x 9/1 band framed, rosettes, rafter ends
    for v0,v1,face in ((V0+0.35,V0+2.5,"S"),(V1-2.5,V1-0.35,"N")):
        s.walls(U0+3.6,U1-5.6,v0,v1,4.15,5.45,sides="EW"+face)
        s.roof_shed_v(U0+3.6,U1-5.6,v0,v1,5.45 if face=="S" else 5.9,5.9 if face=="S" else 5.45)
        seg=((U0+3.6,v0 if face=="S" else v1),(U1-5.6,v0 if face=="S" else v1))
        for t in (0.2,0.5,0.8): s.win(seg,t,1.0,4.4,5.25)
    for t in (0.18,0.38,0.58,0.78):  # sunporch band: regular 9/1 with muntin grid
        v=V0+DP*t
        for dv in (-0.34,0,0.34): s.box(U1-0.14,U1+0.04,v+dv-0.035,v+dv+0.035,0.75,2.55,mat="trim")
        s.box(U1-0.14,U1+0.04,v-0.68,v+0.68,1.95,2.02,mat="trim")
    s.box(U1-0.16,U1+0.1,V0+0.55,V1-0.55,2.55,2.88,mat="trim")  # sunporch head band
    s.box(U1-0.16,U1+0.1,V0+0.55,V1-0.55,0.42,0.75,mat="trim")
    for dv in (-3.4,3.4): s.box(U1-0.2,U1+0.08,CV+dv-0.3,CV+dv+0.3,2.58,3.18,mat="accent")  # rosette blocks on sunporch head band
    s.brackets(SEG_S,3.8,n=11); s.brackets(SEG_N,3.8,n=11)  # curved rafter-end row

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8m 1.5 stories; front-gable ridge total 6.9m.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

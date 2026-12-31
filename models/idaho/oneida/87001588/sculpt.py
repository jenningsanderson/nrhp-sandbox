#!/usr/bin/env python3
"""Oneida County Courthouse (87001588), Court St., Malad, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-5).
1939 WPA Art Deco Oneida County Courthouse, detached rectangular two-story on raised basement, front five bays with centered outset entry bay and flanking bays successively set back, two sets of double doors with vestibule, etched transom 'Oneida County' (lettering not modelled), steel/concrete frame veneered pressed brick common bond mottled yellow to burnt orange, soldier rows above windows/below cornice, header sills, concrete watercourse, flat roof, cream terra cotta foliate/sheaf/zigzag on fluted entrance pillars, entry surround, cornice string courses and planters, successively set-back geometric/foliate terra cotta pillars. Photo 1 viewed: tall terra-cotta entry tower center, brick wings, banded parapet.
MATCH: Point-in-footprint, corrected score 90.0, dist 0.0 m, area 440.5 m2, 20.3x22.0 m; margin over next candidate (3.4). Front taken as east face toward Court St. (same frontage as Presbyterian church east entry south of it); flagged for judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame ANG=0: u=east, v=north (m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87001588"; NAME="Oneida County Courthouse"; GERS="cf7b48e8-c620-45dc-b4bd-d7dabd09766b"
ANG=0.0; EAVE=9.5; TOTAL=10.8
WALL=[0.62, 0.42, 0.3, 1]; ROOF=[0.48, 0.45, 0.42, 1]; ACCENT=[0.9, 0.85, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-112.243865, 42.1864515)
FOOTPRINTS=[
 {'gersId': "cf7b48e8-c620-45dc-b4bd-d7dabd09766b", 'version': 2, 'outline': [[-112.243744, 42.186352], [-112.243742, 42.18655], [-112.243986, 42.186551], [-112.243988, 42.186353], [-112.243744, 42.186352]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000029266f80990f5cc0a8c5e061da17454058aa0b78990f5cc0ce88d2dee0174540a4ab74779d0f5cc09f0436e7e01745407427d87f9d0f5cc07841446ada17454029266f80990f5cc0a8c5e061da174540",-112.243865,42.1864515)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-10.15,10.15,-11.0,11.0
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1)); SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE-0.15,EAVE+0.15,mat="roof")
    s.walls(U1-0.0,U1+0.0,-3.1,3.1,0,11.3,sides="NS")
    s.box(U1-1.15,U1+0.55,-3.1,3.1,11.05,11.45,mat="trim")
    s.win(SEG_E,0.5,2.3,1.25,4.9,"door")
    s.win(SEG_E,0.5,2.0,6.1,8.9)
    for t in (0.13,0.31,0.69,0.87):
        s.win(SEG_E,t,1.55,2.3,5.2); s.win(SEG_E,t,1.55,6.1,8.9)
    for seg in (SEG_N,SEG_S):
        for t in (0.2,0.42,0.64,0.86):
            s.win(seg,t,1.45,2.3,5.2); s.win(seg,t,1.45,6.1,8.9)
    for t in (0.25,0.5,0.75):
        s.win(SEG_W,t,1.45,2.3,5.2); s.win(SEG_W,t,1.45,6.1,8.9)
    s.band(U0,U1,V0,V1,0,1.25,mat="accent",off=0.09)
    s.band(U0,U1,V0,V1,8.95,9.5,mat="trim",off=0.1)
    for v in (-3.35,3.35): s.box(U1-0.35,U1+0.45,v-0.42,v+0.42,1.25,11.3,mat="trim")
    for v in (-4.15,4.15): s.box(U1-0.2,U1+0.28,v-0.3,v+0.3,1.25,9.5,mat="trim")
    s.box(U1-0.1,U1+0.42,-1.7,1.7,5.15,5.95,mat="trim")
    s.steps(SEG_E,0.5,w=3.6,top=1.25,n=5)
    for v in (-4.6,4.6): s.box(U1+0.2,U1+1.5,v-0.8,v+0.8,0,1.05,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 10.8m from nomination form, story count and photo proportion; Overture height used as cross-check only.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

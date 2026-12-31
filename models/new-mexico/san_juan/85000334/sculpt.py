#!/usr/bin/env python3
"""McCoy-Maddox House (85000334), NW corner of Maddox and NE Aztec Blvd., Aztec.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (NE street facade). McCoy-Maddox House c.1895 earliest Hipped Cottage, grey sandstone rubble foundation, Flemish/common bond brick, wood sills segmental splayed arches, chamfered porch posts cut-out brackets stick frieze, pointed shingles porch/dormer gables, small porch + two dormers added c.1900, 10ft-square hipped brick summer kitchen 30ft SW (not modelled). Photo: brick hip roof, central dormer, bay window, porch right.
MATCH: Assumptive nearest <=25m: 180m2 residential/house footprint 7.3m NE of point at NW corner Maddox/NE Aztec Blvd, NE facade to street as documented; score 32.7, road evidence corner lot. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at -30deg, v outward to front (+v = front);
model envelope 14.0x11.0m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000334"; NAME='McCoy-Maddox House'; GERS="677aef89-69b3-4fac-ae99-64b499cfc057"
ANG=-30; EAVE=3.8; TOTAL=6.4; W=14.0; D=11.0
OU=0.0; OV=0.0
WALL=[0.56, 0.34, 0.27, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-107.98969985,36.829377425)
FOOTPRINTS=[
 {'gersId': '677aef89-69b3-4fac-ae99-64b499cfc057', 'version': 3, 'outline': [[-107.9897302, 36.8294327], [-107.989744, 36.8294073], [-107.9897702, 36.8294165], [-107.9898106, 36.8293427], [-107.9896389, 36.8292825], [-107.9895985, 36.8293564], [-107.9896601, 36.829378], [-107.9896463, 36.8294033]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000443756bd57ff5ac0d25dc8d92a6a424062da37f757ff5ac02648b6042a6a42408be31b6558ff5ac0a321e3512a6a4240fc0e8f0e59ff5ac092d6cee6276a42405d96653e56ff5ac09352d0ed256a4240ec6af29455ff5ac0395dbb59286a4240fde9509756ff5ac0cd02ed0e296a4240e0466f5d56ff5ac0e55828e3296a4240443756bd57ff5ac0d25dc8d92a6a4240",-107.98969985,36.829377425)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.2,over=0.45)
    s.win(F,0.72,1.1,0.2,2.85,'door')
    s.box(U0+0.8,U0+3.3,V1,V1+0.75,0.45,3.35,mat='wall')  # bay window, grounded
    for t in (0.22,0.5,0.78): s.win(((U0+0.8,V1+0.75),(U0+3.3,V1+0.75)),t,0.72,1.05,2.9,'arch')
    for t in (0.3,0.65):
        s.win(Lf,t,0.95,0.95,2.85,'arch'); s.win(Rt,t,0.95,0.95,2.85,'arch'); s.win(Bk,t,0.95,0.95,2.85,'arch')
    s.dormer(OU-1.6,V1-1.15,'N',4.0,w=2.7,h=2.05,depth=1.9)  # large front dormer at photo scale
    s.dormer(OU+1.8,V0+1.1,'S',4.15,w=1.5,h=1.45,depth=1.4)
    s.box(OU-0.4,U1-0.4,V1,V1+2.0,0,0.35,mat='trim')  # central porch floor
    s.roof_gable(OU-0.4,U1-0.4,V1-0.1,V1+2.0,3.05,4.15,axis='v',over=0.18)  # gabled porch roof
    for cu in (OU-0.1,OU+2.4,U1-0.75):
        s.box(cu-0.12,cu+0.12,V1+1.62,V1+1.86,0.35,3.05,mat='trim')  # chamfered porch posts
    s.brackets(((OU-0.3,V1+1.85),(U1-0.5,V1+1.85)),3.05,n=7)  # cut-out brackets / stick frieze
    s.rail(((OU-0.2,V1+1.78),(U1-0.6,V1+1.78)),0.4,1.2,n=11)
    s.band(U0,U1,V0,V1,0,0.55,mat='accent',off=0.09)  # sandstone rubble foundation
    s.chimney(OU+2.4,OV-0.8,5.4,6.9,0.65,mat='wall')
    s.steps(F,0.72,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story + hip/dormers from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

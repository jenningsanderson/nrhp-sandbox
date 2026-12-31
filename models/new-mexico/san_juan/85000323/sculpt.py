#!/usr/bin/env python3
"""American Hotel (85000323), 300 S. Main, Aztec.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (3/4 view). 1906-07 two-story Decorative Brick hotel, 300 S. Main, Flemish/common bond, stone foundation, projecting buff brick sills, splayed segmental arches red mortar, zipper/dentil cornice with corbeled pilasters, single door with transom, reconstructed front porch lathe-turned rail/columns, bricked-in second-story windows reopened 1981, shorter first-floor windows. Photo: long ~7-bay upper facade, flat parapet roof, porch across front.
MATCH: REASSIGNED by size/fragmentation: top candidate b77926b7 (94m2, 18.0x5.0m strip, score 35.6) is a front fragment too shallow for the two-story hotel; f38c9d97 (86m2) too small. Chosen 0611a431 (183m2, 18.5x13.2m, 20.3m, score 19.7) east of Main St matching long hotel block across from Aztec Motor Co. (301 S. Main); road evidence Main St east side. Fragmented footprint, anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 70deg, v outward to front (+v = front);
model envelope 18.0x12.5m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000323"; NAME='American Hotel'; GERS="0611a431-97ed-4f38-b1ce-0d735012d5cc"
ANG=70; EAVE=7.4; TOTAL=8.1; W=18.0; D=12.5
OU=0.0; OV=0.0
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.38, 0.36, 0.35, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-107.9989406875,36.8186798375)
FOOTPRINTS=[
 {'gersId': '0611a431-97ed-4f38-b1ce-0d735012d5cc', 'version': 2, 'outline': [[-107.9989735, 36.8187293], [-107.9989971, 36.818675], [-107.998964, 36.8186658], [-107.9989924, 36.8186004], [-107.9988979, 36.8185741], [-107.9988328, 36.8187238], [-107.9989274, 36.8187502], [-107.9989404, 36.8187201]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000086048c2eefff5ac074e3271fcc68424020538891efff5ac0c286a757ca6842406878b306efff5ac045ad7a0aca684240f7bcd17defff5ac00b3fdde5c7684240c22275f1edff5ac0236d3e09c7684240048b68e0ecff5ac07aba04f1cb6842400385306deeff5ac0f64b7acecc684240cd29b7a3eeff5ac0f709fbd1cb68424086048c2eefff5ac074e3271fcc684240",-107.9989406875,36.8186798375)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.8,U1-0.8,V0+0.8,V1-0.8,EAVE,TOTAL-0.35,mat='roof')  # roof plane inset/demoted
    s.walls(U0,U1,V0,V1,EAVE,TOTAL)  # full brick parapet, all elevations
    for t in (0.08,0.22,0.36,0.64,0.78,0.92):
        s.win(F,t,1.45,4.55,6.65,'arch'); s.win(F,t,1.32,1.6,3.15,'arch')  # segmental arches: wide, shallow rise
    s.win(F,0.5,1.2,0.2,2.9,'door'); s.win(F,0.5,1.45,4.55,6.65,'arch')
    for t in (0.3,0.7):
        s.win(Lf,t,1.25,4.55,6.65,'arch'); s.win(Rt,t,1.25,4.55,6.65,'arch')
        s.win(Bk,t,1.2,1.6,3.15,'arch'); s.win(Bk,t,1.25,4.55,6.65,'arch')
    s.box(U0+0.4,U1-0.4,V1,V1+1.7,0,0.35,mat='trim')
    s.box(U0+0.4,U1-0.4,V1,V1+1.85,3.35,3.55,mat='roof')
    for i in range(7): s.column(U0+1.2+i*(W-2.4)/6,V1+1.55,0.35,3.35,0.09)
    s.rail(((U0+0.5,V1+1.6),(U1-0.5,V1+1.6)),0.4,1.25,n=17)
    s.band(U0,U1,V0,V1,6.95,7.4,mat='trim',off=0.1)
    s.band(U0,U1,V0,V1,3.55,3.75,mat='trim',off=0.07)
    for i in range(8): s.box(U0+i*W/7-0.15,U0+i*W/7+0.15,V1,V1+0.2,0.4,7.0,mat='trim')  # corbeled buff-brick pilasters
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.1)  # stone foundation
    s.box(U0,U1,V1,V1+0.14,4.32,4.52,mat='trim')  # buff sill course, upper floor
    s.box(U0,U1,V1,V1+0.14,1.38,1.58,mat='trim')  # buff sill course, ground floor
    s.box(OU-3.4,OU+3.4,V1,V1+0.16,3.78,4.28,mat='accent')  # hotel sign band over porch
    for i in range(9): s.box(OU-3.0+i*0.75,OU-2.68+i*0.75,V1+0.16,V1+0.22,3.9,4.16,mat='trim')
    s.brackets(F,6.95,n=25)  # dentil/zipper cornice course
    s.rail(((U0+0.5,V1+1.6),(U1-0.5,V1+1.6)),3.6,4.55,n=25)  # upper balcony rail over ground porch (photo)
    for i in range(7): s.column(U0+1.2+i*(W-2.4)/6,V1+1.55,3.55,6.85,0.07)  # balcony posts
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two stories + parapet from Section 7 and photo proportion.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()

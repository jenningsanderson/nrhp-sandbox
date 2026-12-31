#!/usr/bin/env python3
"""Tishomingo City Hall (75001565), W. Main St., Tishomingo.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok2-1). 1902 Bank of the Chickasaw Nation / Tishomingo City Hall: 2-story granite, 25x140ft, unusual corner entrance with ornate belfry tower at NW, arched stair entrance near center, large metal eagle formerly atop corner column (lost). Photo 1 from NW: rusticated granite, tower with arched openings and pyramidal cap, regular tall 2nd-floor windows, arched ground openings, parapet with raised center block, vertical sign at corner.
MATCH: nearest candidate 13.3m score 26.7 named Chickasaw Nation Information Center, area 1205.9m2 vs nomination 325m2 = merged complex; rejected as whole, bank sub-block placed on north (Main St) strip of footprint at nomination dimensions; identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east; model rect u[-21,21] v[27.5,35.5] m about anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75001565"; NAME='Tishomingo City Hall'; GERS="e7b67033-5996-4b55-bebf-58c2bb39fa68"
ANG=0; EAVE=8.0; TOTAL=12.0
U0,U1,V0,V1=-21,21,27.5,35.5
WALL=[0.55, 0.5, 0.46, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-96.68171704,34.23670965)
FOOTPRINTS=[
 {'gersId': 'e7b67033-5996-4b55-bebf-58c2bb39fa68', 'version': 2, 'outline': [[-96.6815582, 34.2368498], [-96.6815636, 34.2369319], [-96.6816521, 34.2369208], [-96.6817419, 34.2368498], [-96.6817446, 34.2368631], [-96.6818546, 34.2368487], [-96.6818452, 34.2368055], [-96.6818895, 34.2367988], [-96.6818868, 34.2367567], [-96.6819579, 34.23675], [-96.6819377, 34.2366502], [-96.6819109, 34.2366525], [-96.6819029, 34.2365859], [-96.68186, 34.2365882], [-96.6818345, 34.2364795], [-96.6816548, 34.2364995], [-96.6816695, 34.2365327], [-96.6816266, 34.2365383], [-96.68164, 34.2365893], [-96.681691, 34.236576], [-96.681703, 34.2366148], [-96.6815971, 34.2366336], [-96.6816092, 34.2366669], [-96.6814858, 34.2366902], [-96.6815005, 34.2367722], [-96.6816253, 34.2367567], [-96.6815569, 34.2368287], [-96.681577, 34.2368398], [-96.6815582, 34.2368498]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d00000085d448a69e2b58c036882018511e41403809efbc9e2b58c088f0d4c8531e4140fb2f2130a02b58c0ffdeb76b531e41400734c7a8a12b58c036882018511e4140604e1ab4a12b58c08910b287511e414023e87981a32b58c0d14ce60e511e4140d0bb0c5aa32b58c0a80183a44f1e4140177fdb13a42b58c0b4dd4e6c4f1e4140be648808a42b58c0f0cd250b4e1e4140ed6fbf32a52b58c0fca9f1d24d1e414035da05dea42b58c0c2cbc28d4a1e41404d929d6da42b58c021020ea14a1e41400ba30f4ca42b58c0ed985f72481e4140d61c2098a32b58c04ccfaa85481e414035b22b2da32b58c05456d3f5441e4140554a743ba02b58c09b02999d451e4140904b1c79a02b58c0a07719b4461e41405bc52cc59f2b58c02f6013e3461e41404fe960fd9f2b58c0b10ae58e481e414090be49d3a02b58c05e82531f481e414072a59e05a12b58c0f2dfcd64491e41401a6371499f2b58c03f9182024a1e4140c6a9317c9f2b58c0dac5d9194b1e41400fec9d769d2b58c050244edd4b1e41404aed45b49d2b58c00dcd2b8d4e1e414013e8b8bf9f2b58c0f0cd250b4e1e41403ef7d4a09e2b58c089a02067501e41402c2d23f59e2b58c012b23dc4501e414085d448a69e2b58c036882018511e4140",-96.68171704,34.23670965)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.35,mat='roof')  # flat roof behind parapet
    s.walls(U0,U0+5.5,V0-0.4,V1+0.4,0,10.2)  # NW corner tower
    [s.win(F,t,1.15,4.6,7.3,'arch') for t in (0.16,0.26,0.36,0.46,0.56,0.66,0.76,0.86,0.95)]
    [s.win(F,t,1.5,0.7,3.6,'arch') for t in (0.18,0.32,0.66,0.8,0.93)]
    s.win(F,0.5,1.8,0.2,3.8,'arch')  # central arched stair entrance
    [s.win(Bk,t,1.1,4.6,7.3,'arch') for t in (0.2,0.4,0.6,0.8)]
    s.win(Lf,0.5,1.7,0.2,3.9,'arch')  # corner entrance west face
    s.pyramid(U0+2.75,(V0+V1)/2,3.1,4.4,10.2,TOTAL)  # tower cap
    s.win(F,0.065,1.0,8.3,9.9,'arch'); s.win(Lf,0.5,1.0,8.3,9.9,'arch')  # belfry arches
    s.column(U0-0.5,V1+0.7,0,8.6,0.22)  # corner column (eagle lost, not modelled)
    s.band(U0,U1,V0,V1,7.65,8.0,mat='trim',off=0.1); s.band(U0,U1,V0,V1,4.05,4.35,mat='trim',off=0.08)
    s.box(-3,3,V1-0.2,V1+0.25,EAVE,EAVE+0.9,mat='wall')  # raised parapet block
    s.box(U0+4.2,U0+4.7,V1,V1+0.18,4.6,7.6,mat='accent')  # vertical corner sign (lettering not modelled)
    # stage5: rusticated granite coursing, paired belfry arches, corner-entry steps
    for h in (1.4,2.8,5.6,6.9): s.band(U0,U1,V0,V1,h,h+0.14,mat='accent',off=0.04)
    s.win(F,0.04,0.7,8.3,9.9,'arch'); s.win(F,0.09,0.7,8.3,9.9,'arch')
    s.steps(Lf,0.5,w=2.4,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 12.0m from nomination dimensions/storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

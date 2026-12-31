#!/usr/bin/env python3
"""Pond, Florence and John R., House (13000773), 1875 NM 170, La Plata.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF not digitized (placeholder). C.1890 Georgian Revival, two-story sandstone ashlar block E-W axis, front east to NM 170, truncated hipped roof fiberglass shingles, unornamented wood cornice, thick stone sills/lintels, 2/2 windows (22 in oldest section), single-story rear (west) wing with shed roof, enclosed south porch split-log, south bay window 4x 1/1 sections, flagstone terrace east.
MATCH: Assumptive nearest <=25m: 94m2 ML footprint 8.3m west of NRHP point, west of NM 170 with east front as documented (road evidence); score 31.7. Footprint is fragmentary (two-story block only, rear wing/porches outside trace); height 1.76m in Overture is bogus and unused. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at -90deg, v outward to front (+v = front);
model envelope 8.4x11.2m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="13000773"; NAME='Pond, Florence and John R., House'; GERS="3276e5aa-e474-4e7e-991d-43e158d40757"
ANG=-90; EAVE=6.4; TOTAL=8.6; W=8.4; D=11.2
OU=0.0; OV=0.0
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="ashlar"
ANCHOR=(-108.187229625,36.98966265)
FOOTPRINTS=[
 {'gersId': '3276e5aa-e474-4e7e-991d-43e158d40757', 'version': 4, 'outline': [[-108.187168, 36.9897005], [-108.1872939, 36.9896976], [-108.1872913, 36.9896248], [-108.1871653, 36.9896277]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e5b67d8ffa0b5bc0dc2a8881ae7e424061cf8d9ffc0b5bc000773469ae7e4240d214a694fc0b5bc0c0a78306ac7e42408c9c2a84fa0b5bc09c5bd71eac7e4240e5b67d8ffa0b5bc0dc2a8881ae7e4240",-108.187229625,36.98966265)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(OU-1.2,U1,V0,V1,0,EAVE)  # historic two-story ashlar core reads first
    s.roof_hip(OU-1.2,U1,V0,V1,EAVE,TOTAL,2.2)
    s.box(OU+0.9,OU+2.1,V0+2.4,V1-2.4,TOTAL-0.18,TOTAL+0.02,mat='roof')  # truncated hip ridge cap
    s.walls(U0,OU-1.2,V0+0.8,V1-0.8,0,2.85,mat='roof')  # rear wing demoted: lower, muted, outside trace
    s.roof_shed_u(U0,OU-1.2,V0+0.8,V1-0.8,3.45,2.85)
    for t in (0.22,0.78):
        s.win(F,t,0.95,1.0,2.7); s.win(F,t,0.95,3.9,5.6)
    s.win(F,0.5,1.15,0.15,2.75,'door'); s.win(F,0.5,0.95,3.9,5.6)
    for t in (0.3,0.55,0.8):
        s.win(Lf,t,0.9,1.0,2.7)
        s.win(((OU-1.2,V0),(OU-1.2,V1)),t,0.9,3.9,5.6)  # upper sash on core wall, not over wing roof
        s.win(Rt,t,0.9,1.0,2.7); s.win(Rt,t,0.9,3.9,5.6)
    s.box(OU+0.6,OU+2.6,V1,V1+0.65,0,3.1,mat='wall')  # south bay, grounded
    for t in (0.18,0.4,0.62,0.84): s.win(((OU+0.6,V1+0.65),(OU+2.6,V1+0.65)),t,0.38,1.05,2.75)  # 4x 1/1 bay sections
    s.box(U1,U1+0.95,OV-2.2,OV+0.9,0,2.6,mat='roof')  # enclosed split-log porch demoted below core
    s.roof_shed_u(U1,U1+0.95,OV-2.2,OV+0.9,2.95,2.6)
    s.win(((U1+0.95,OV-2.2),(U1+0.95,OV+0.9)),0.5,1.1,1.0,2.5)
    s.box(U0+1.0,U1-0.5,V1,V1+1.7,0,0.18,mat='trim')  # flagstone terrace, east front
    for t in (0.35,0.65): s.win(Bk,t,0.9,1.0,2.5); s.win(Bk,t,0.9,3.9,5.6)
    s.band(OU-1.2,U1,V0,V1,5.95,6.4,mat='trim',off=0.14)  # unornamented wood cornice, core only
    s.band(OU-1.2,U1,V0,V1,0.8,1.0,mat='trim',off=0.1)  # thick stone sills
    s.band(OU-1.2,U1,V0,V1,2.7,2.88,mat='trim',off=0.1)  # stone lintels, ground floor
    s.band(OU-1.2,U1,V0,V1,5.6,5.78,mat='trim',off=0.1)  # stone lintels, upper floor
    s.band(OU-1.2,U1,V0,V1,3.7,3.9,mat='trim',off=0.09)  # upper sill course
    s.steps(F,0.5,w=2.6,top=0.3,n=2)
    s.chimney(OU+1.8,OV,7.4,9.0,0.7,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-story block + truncated hip from Section 7/photo-less proportion; no Overture height used.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()

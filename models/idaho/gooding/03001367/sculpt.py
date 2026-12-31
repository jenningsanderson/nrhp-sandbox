#!/usr/bin/env python3
"""Schubert Theatre (03001367), 402 Main St., Gooding, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1920 two-story red-brick two-part commercial theatre facing west, three bays (wide centre, double pilasters), recessed ticket-booth entry with red ceramic tile, paired 1/1 sash above (pair per flanking bay, two pairs centre), heavy classical wood cornice over brick corbeling, flat roof, 2.5-story fly at rear, chimney in SW corner of fly, plain north elevation with three doors. Photos 1-3 viewed (front, SE, SSE); marquee removed.
MATCH: Chosen b468edac v4 score32.0 dist8.0m area147.6m2, nearest, assumptive flagged (score<34, <=25m on Main St). Rejected d1e72663 (221m2, south, 500-block latitude, abutting one-story neighbour) and 3d80834b (133m2 north segment) as neighbouring/fragment footprints; chosen outline appears truncated/fragmented vs auditorium depth, flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 9.7m at 90deg, v depth 16.0m.
STAGE-5 RE-ROOT (match-bug correction): corrected top candidate d4f7c0fc v4 score32.2 dist7.8m area565.6m2 replaces wrong footprint ~60-150m from NRHP point. Identity check: outline 36.9m E-W depth x 15.3m N-S frontage, height 7.46m~eave; theatre faces west, auditorium/fly depth east. Anchor=vertex-mean [-114.71252369999999, 42.9415269].
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03001367"; NAME='Schubert Theatre'; GERS="d4f7c0fc-5bd5-45c4-9f80-af688d1cc152"
ANG=90; EAVE=7.6; TOTAL=9.4; W=15.3; D=36.9
WALL=[0.55, 0.28, 0.22, 1]; ROOF=[0.25, 0.23, 0.22, 1]; ACCENT=[0.16, 0.2, 0.24, 1]  ; TEXTURE="brick"  # dark glass accent
ANCHOR=(-114.71252369999999,42.9415269)
FOOTPRINTS=[
 {'gersId': 'd4f7c0fc-5bd5-45c4-9f80-af688d1cc152', 'version': 4, 'outline': [[-114.7127509, 42.9415952], [-114.7127498, 42.9414567], [-114.7122965, 42.9414586], [-114.7122976, 42.9415971], [-114.7127509, 42.9415952]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000746cf3b59dad5cc00909073186784540c14e56b19dad5cc0d08c34a78178454089230f4496ad5cc0dbc424b7817845403c41ac4896ad5cc01541f74086784540746cf3b59dad5cc00909073186784540",-114.71252369999999,42.9415269)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # u=north (15.3m frontage), v=west (front v=+D2, rear/fly east v=-D2)
    s.walls(-W2,W2,6.0,D2,0,EAVE)            # two-story front block
    s.walls(-W2,W2,-8.0,6.0,0,EAVE)          # auditorium
    s.walls(-W2,W2,-D2,-8.0,0,TOTAL-0.4)     # 2.5-story fly at rear
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE-0.25,EAVE,mat='trim')
    s.box(-W2,W2,-D2,-8.0,TOTAL-0.4,TOTAL,mat='roof')
    F=((-W2,D2),(W2,D2)); N=((W2,D2),(W2,-D2))  # west front; north side
    s.win(F,0.5,3.4,0.2,3.6,'door')
    for u in (-5.5,5.5): s.win(F,(u+W2)/W,2.6,0.7,3.4)  # flanking fixed windows
    for u in (-6.2,-4.6,-2.4,-0.9,0.9,2.4,4.6,6.2): s.win(F,(u+W2)/W,0.9,4.6,6.7)  # pair/flanking + two pairs centre
    for t in (0.08,0.5,0.9): s.win(N,t,1.0,0.2,2.6,'door')  # three north doors
    s.win(N,0.06,0.9,4.6,6.4); s.win(N,0.13,0.9,4.6,6.4)  # north pair near front corner
    s.band(-W2,W2,6.0,D2,6.9,7.6,mat='trim',off=0.18)  # heavy cornice/corbeling, front block
    for u in (-3.72,-3.08,3.08,3.72): s.box(u-0.16,u+0.16,D2,D2+0.18,0,7.6,mat='trim')  # double pilasters
    s.box(-1.1,1.1,D2-0.7,D2+0.25,0,2.7,mat='wall')  # recessed red-tile ticket booth
    # marquee removed per nomination/photos: no marquee slab (stage-5 fix)
    for u in (-5.5,5.5): s.box(u-1.5,u+1.5,D2,D2+0.16,3.45,3.75,mat='trim')  # decorative lintels
    s.chimney(-W2+0.7,-8.8,TOTAL-1.2,TOTAL+0.7,0.8)  # SW corner of fly
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 9.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

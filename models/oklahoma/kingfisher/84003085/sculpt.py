#!/usr/bin/env python3
"""Farmers and Merchants National Bank (84003085), 197 S. Main St., Hennessey.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1890 two-story four-bay bank, west ashlar facade, stucco red-brick other sides, common walls N/S, flat roof with stepped battlement parapets N/S, central metal/glass entrance + three copper-framed display windows + south second-storey door on first floor, small bracketed porch over main entrance, two Doric pilasters/columns full first-floor height, frieze inscription Farmers & Merchants Nat'l Bank (lettering not modelled), four 1/1 second-storey windows with ashlar lintels/sills, north side four 1/1 windows, rear east doors + fire stair + four 1/1 windows. Photo 1 front viewed.
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 343.0m2, margin 51.7 over adjacent common-wall neighbour (190.2m2, 1.7m); footprint 15.7m N-S facade x 21.9m deep, common-wall row fits nomination. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.7m at 90deg, v depth 21.9m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003085"; NAME="Farmers and Merchants National Bank"; GERS="4c56aaac-5969-4e4c-9023-f21ada7c0a83"
ANG=90; EAVE=8.2; TOTAL=8.7; W=15.7; D=21.9
WALL=[0.72, 0.66, 0.57, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.2, 0.19, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-97.89865395,36.10898925)
FOOTPRINTS=[
 {'gersId': '4c56aaac-5969-4e4c-9023-f21ada7c0a83', 'version': 1, 'outline': [[-97.8985321, 36.10906], [-97.8987756, 36.1090602], [-97.8987758, 36.1089186], [-97.8985323, 36.1089182], [-97.8985321, 36.10906]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fff9c78c817958c0a0a696adf50d4240561c188a857958c0ca2544aff50d4240ebdbee8a857958c08b76700bf10d424094b99e8d817958c037781508f10d4240fff9c78c817958c0a0a696adf50d4240",-97.89865395,36.10898925)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.15,EAVE,mat='roof')  # flat roof behind parapet
    F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); N=((W2,D2),(W2,-D2)); S=((-W2,-D2),(-W2,D2))
    for t in (0.14,0.38,0.62,0.86): s.win(F,t,1.15,5.15,7.15)  # four 1/1 upper windows
    s.win(F,0.5,1.5,0.15,3.35,'door')  # central entrance
    for t in (0.16,0.34,0.66): s.win(F,t,1.9,0.75,3.6)  # copper display windows
    s.win(F,0.88,1.05,0.15,3.1,'door')  # south second-storey door
    for t in (0.22,0.42,0.62,0.82): s.win(N,t,1.0,4.9,6.7)  # north side windows (above common wall)
    for t in (0.28,0.72):
        s.win(Bk,t,1.0,1.4,3.3); s.win(Bk,t,1.0,5.0,6.9)
    s.win(Bk,0.5,1.1,0.15,2.6,'door'); s.win(Bk,0.5,1.1,4.2,6.4,'door')
    F=((-W2,D2),(W2,D2))
    for u in (-3.85,3.85):  # two Doric columns/pilasters, first floor
        s.column(u,D2+0.28,0.25,4.05,0.34,mat='trim')
        s.box(u-0.48,u+0.48,D2,D2+0.55,4.05,4.35,mat='trim')
        s.box(u-0.48,u+0.48,D2,D2+0.55,0.0,0.3,mat='trim')
    s.box(-W2,W2,D2,D2+0.14,4.35,4.95,mat='trim')  # inscription frieze (lettering not modelled)
    s.band(-W2,W2,-D2,D2,7.75,8.2,mat='trim',off=0.09)  # parapet cornice
    for u in (-W2+0.45,W2-0.45): s.box(u-0.45,u+0.45,D2-0.35,D2+0.12,EAVE,8.7,mat='wall')  # stepped corner battlements
    s.box(-1.35,1.35,D2,D2+0.95,3.55,3.72,mat='trim')  # entrance porch canopy
    s.brackets(((-1.2,D2+0.85),(1.2,D2+0.85)),3.55,n=3)
    # rear fire stair (simplified flights/landing)
    s.box(-1.5,1.5,-D2-1.0,-D2,4.05,4.2,mat='accent')
    for i in range(7): s.box(1.5+i*0.32,1.82+i*0.32,-D2-1.0,-D2-0.15,3.7-i*0.52,3.85-i*0.52,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 8.7m (parapet) from two-story photo proportion; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

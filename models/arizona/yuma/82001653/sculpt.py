#!/usr/bin/env python3
"""Power Apartments (82001653), 20 W. 3rd St., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. 1915 two-story double-brick Spanish Colonial Revival apartments, rectangular about 60ft wide x 20ft deep x 22ft high, bracketed cornice with red-tiled upper surface, segmental entry hood with returns on pilasters and pair of columns, window recess with bracketed wrought-iron railing above entry, flat and round-topped front windows, block addition on east side. Photo: south and west facades, tall chimney.
MATCH: identity_held: nearest footprint 21x27m/414m2 is merged with rear/east additions vs documented 60x20ft block; modelled documented front block at footprint south edge plus east addition, openings on modelled walls only. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.0m at 179.7deg, v depth 27.3m, front facade at +v (front S). Modelled main mass u -9.0..9.6, v 8.6..15.9; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Front block resized to documented 60x20 ft (18.29x6.10 m) at footprint front edge, east addition attached to its rear; saturated red flat roof muted (tile kept to cornice cap). Merged-footprint identity remains held.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001653"; NAME="Power Apartments"; GERS="387f9060-c7f2-48d3-893e-d217ea24f62a"
ANG=179.75; EAVE=6.7; TOTAL=7.1; W=21.05; D=27.28
WALL=[0.62, 0.44, 0.36, 1]; ROOF=[0.52, 0.42, 0.36, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-114.61978061,32.72290441)
U0,U1,V0,V1=-8.85,9.44,9.82,15.92  # modelled main mass (stage-5, documented dims)
FOOTPRINTS=[
 {'gersId': '387f9060-c7f2-48d3-893e-d217ea24f62a', 'version': 2, 'outline': [[-114.6196847, 32.7230043], [-114.6198956, 32.7230014], [-114.6198921, 32.7229647], [-114.619824, 32.7229649], [-114.6198236, 32.7228259], [-114.6198314, 32.722825], [-114.619828, 32.7227584], [-114.6196721, 32.7227575], [-114.619671, 32.7229705], [-114.6196836, 32.7229715], [-114.6196847, 32.7230043]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000381504eaa8a75cc006afa7678b5c4040cc3b985eaca75cc02afb534f8b5c40401f23ea4faca75cc0cb54771b8a5c4040a8514832aba75cc0f5d3241d8a5c40407fd29a30aba75cc0d399208f855c40402b025251aba75cc098dd9387855c404049490f43aba75cc06374e558835c404098ef2ab5a8a75cc028b85851835c4040e5d18db0a8a75cc084bc1e4c8a5c404086f766e5a8a75cc0543882548a5c4040381504eaa8a75cc006afa7678b5c4040",-114.61978061,32.72290441)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,6.7)  # documented 60x20 ft front block
    s.box(U0,U1,V0,V1,6.58,6.7,mat='roof')
    s.band(U0,U1,V0,V1,6.7,7.1,mat='wall',off=0.04)
    s.walls(6.19,10.61,-1.53,V0,0,4.2)  # east/rear addition, attached
    s.box(6.19,10.61,-1.53,V0,4.08,4.2,mat='roof')
    s.band(6.19,10.61,-1.53,V0,4.2,4.5,mat='wall',off=0.04)
    for t in (0.14,0.32,0.68,0.86):
        s.win(((U0,V1),(U1,V1)),t,1.0,1.0,2.9,'arch')
        s.win(((U1,V1),(U0,V1)),1-t,1.0,3.9,6.0,'rect')
    s.win(((U0,V1),(U1,V1)),0.5,1.5,0.15,3.1,'door')
    s.win(((U0,V1),(U1,V1)),0.5,1.3,3.9,6.0,'rect')
    s.win(((U0,V0),(U0,V1)),0.5,0.95,1.1,2.9,'rect')
    s.win(((U0,V0),(U0,V1)),0.5,0.95,4.0,5.9,'rect')
    s.win(((6.19,V0),(10.61,V0)),0.5,0.9,1.0,2.8,'rect')
    s.band(U0,U1,V0,V1,6.35,6.7,mat='trim',off=0.12); s.brackets(((U0,V1),(U1,V1)),6.35,n=12)
    s.box(U0,U1,V1-0.15,V1+0.35,6.7,7.05,mat='accent')  # red-tile cornice cap only
    s.box(-1.5,1.5,V1,V1+1.1,3.25,3.5,mat='trim')
    s.column(-1.25,V1+0.9,0,3.25,0.11); s.column(1.25,V1+0.9,0,3.25,0.11)
    s.rail(((-0.85,V1+0.08),(0.85,V1+0.08)),3.9,4.8,n=7)
    s.chimney(U0+1.0,V0+0.8,4.5,9.0,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.7m/total 7.1m from nomination form, story count and photo proportion; Overture height 5.53269624710083 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Rankin Octagonal Barn (CR 3, Silverton).
Evidence: Octagonal barn 1890s, eight-sided frame, vertical wide board siding, each side 24 ft, no foundation (sills on stone blocks), corrugated roof in two sectional tiers with clerestory gap, matching octagonal cupola with sectional conical roof, no windows in siding. Photos: low octagonal barn, two-tier conical roof, cupola, centre door on one face.
MATCH: Point-in-footprint score 90, 292.7 m2 octagon c.18.9 m across vs 24 ft sides (c.17.7 m across flats); accepted.
Frame u at 4 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001551"; NAME='Rankin Octagonal Barn'; GERS="15244132-1393-4ffd-bc2c-4700f19e274d"
ANG=4; EAVE=4.4; TOTAL=10.6
WALL=[0.55, 0.42, 0.3, 1]; ROOF=[0.48, 0.48, 0.46, 1]; ACCENT=[0.16, 0.17, 0.18, 1]; TEXTURE="board-and-batten"
ANCHOR=(-81.695490525, 38.9459939375)
FOOTPRINTS=[
 {'gersId': '15244132-1393-4ffd-bc2c-4700f19e274d', 'version': 4, 'outline': [[-81.6953803, 38.9459641], [-81.6953884, 38.9460353], [-81.6954505, 38.946077], [-81.6955416, 38.9460773], [-81.695605, 38.9460257], [-81.6955979, 38.9459532], [-81.6955272, 38.9459067], [-81.6954333, 38.9459122], [-81.6953803, 38.9459641]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000017b25f1c816c54c05458045a157943402301593e816c54c0472e49af17794340295fd042826c54c0b83f170d197943407b40eac0836c54c0767e9b0f19794340c87bd5ca846c54c07756c15e17794340a4ea0dad846c54c0f5c594fe147943409f5e8484836c54c09dc88278137943402903acfa816c54c097f1a5a61379434017b25f1c816c54c05458045a15794340",-81.695490525,38.9459939375)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    # Stage 5 (judge fix): two roof tiers rebuilt as aligned octagonal
    # frustums with a clean inset clerestory gap (no intersection
    # triangles); unevidenced eave brackets and rear door removed; flat
    # finial bar replaced with small cap/finial. Clerestory band dark
    # accent so tiers read separately.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    oct_pts=[(9.3,-4.0),(9.2,3.9),(4.1,8.9),(-3.7,9.5),(-9.6,4.2),(-9.6,-3.8),(-3.9,-9.4),(4.3,-9.4)]
    def ring(k): return [(u*k,v*k) for u,v in oct_pts]
    def frustum(k0,h0,k1,h1,mat='roof'):
        a,b=ring(k0),ring(k1)
        for i in range(8):
            j=(i+1)%8
            s.B.roof_quad(mat,(s.T(*a[i]),h0),(s.T(*a[j]),h0),
                          (s.T(*b[j]),h1),(s.T(*b[i]),h1))
    s.prism(oct_pts,0,4.4)
    frustum(1.06,4.35,0.62,6.7)            # lower tier, truncated
    s.prism(ring(0.58),6.7,7.5,mat='accent',cap='roof')  # clerestory band
    frustum(0.66,7.5,0.16,9.3)             # upper tier, seated on clerestory
    s.prism(ring(0.15),9.3,10.0,mat='wall',cap='roof')   # octagonal cupola
    frustum(0.185,10.0,0.02,10.9)          # cupola sectional cone
    s.cone(0,0,0.30,10.85,11.45,mat='accent',seg=8)      # finial cap
    W(((9.3,-4.0),(9.2,3.9)),[0.5],3.2,0,3.9,'door')     # sole documented door
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4 m / total 10.6 m from nomination description + photo proportion; Overture height 3.606334924697876 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()

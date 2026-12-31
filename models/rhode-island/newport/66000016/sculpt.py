#!/usr/bin/env python3
"""Wanton-Lyman-Hazard House (66000016), Newport, Newport County, RI.
Evidence: ca.1697 two-story massive frame, single room either side central brick chimney with pilastered top/mammoth size, steeply pitched roof extending front to huge plaster coved cornice, paneled door simple pediment plain pilasters (1782), two-story lean-to across back, sash windows 1772; photo: weatherboarded, five-bay front door right of centre, steep shingle gable, central chimney, stone foundation.
Match: Chosen a55e6493 v4 score60.7 dist9.3m polygon-overlap1.00 area127.5m2 (16.6x7.8m); second candidate 31.3 rejected (smaller, overlap0.05).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 44 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials, stage-5 judge fixes (candidate)."""
import json, sys
from pathlib import Path
REF="66000016"; NAME="Wanton-Lyman-Hazard House"; GERS="a55e6493-922f-4dcb-a35d-a34373453e9a"
ANG=44; EAVE=5.8; TOTAL=10.45
WALL=[0.58,0.56,0.52]; ROOF=[0.40,0.37,0.34]; ACCENT=[0.52,0.31,0.25]; TRIM=[0.92,0.90,0.85]; TEXTURE="clapboard"
ANCHOR=(-71.31260895, 41.49083265)
FOOTPRINTS=[
 {'gersId': 'a55e6493-922f-4dcb-a35d-a34373453e9a', 'version': 4, 'outline': [[-71.3127129, 41.4908055], [-71.3126472, 41.4907553], [-71.312505, 41.4908598], [-71.3125707, 41.49091], [-71.3127129, 41.4908055]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000500000063a2f77c03d451c03599f1b6d2be4440e7cb666902d451c059ebd511d1be444089b5f81400d451c0e7f5717ed4be4440058c892801d451c0c2a38d23d6be444063a2f77c03d451c03599f1b6d2be4440",-71.31260895,41.49083265)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th, gable_panel_step=1.4)

    # u NE along Broadway front, v NW (front is -v/SE side), lean-to rear +v
    s.walls(-7.8,7.8,-3.6,2.2,0.5,5.8); s.roof_gable(-7.8,7.8,-3.6,2.2,5.8,9.3,axis="u",over=0.4)
    s.walls(-7.8,7.8,2.2,4.6,0.5,4.4); s.roof_shed_v(-7.8,7.8,2.2,4.6,5.6,4.4)
    # ==IDENT==
    for u in (-6,-3,0,6):
        s.win(((7.8,-3.6),(-7.8,-3.6)),(7.8-u)/15.6,1.0,1.5,3.3,mat="roof")
        s.win(((7.8,-3.6),(-7.8,-3.6)),(7.8-u)/15.6,1.0,3.9,5.55,mat="roof")
    s.win(((7.8,-3.6),(-7.8,-3.6)),(7.8-3)/15.6,1.0,3.9,5.55,mat="roof")
    s.win(((7.8,-3.6),(-7.8,-3.6)),(7.8-3)/15.6,1.2,0.6,3.3,"door",mat="roof")
    for uu in (2.15,3.85): s.box(uu-0.16,uu+0.16,-3.92,-3.58,0.6,3.35,mat="trim")  # plain pilasters
    import math as _m
    for k in range(7):
        uu=1.95+2.1*(k+0.5)/7; hh=3.38+0.42*(1-abs(k-3)/3.5); s.box(uu-0.17,uu+0.17,-4.0,-3.55,hh,hh+0.24,mat="trim")  # pediment s.steps(((7.8,-3.6),(-7.8,-3.6)),(7.8-3)/15.6,w=1.8,top=0.6,n=3)
    for v in (-1.8,0.6):
        s.win(((7.8,-3.6),(7.8,2.2)),(v+3.6)/5.8,0.95,1.5,3.3,mat="roof")
        s.win(((7.8,-3.6),(7.8,2.2)),(v+3.6)/5.8,0.95,3.9,5.55,mat="roof")
        s.win(((-7.8,2.2),(-7.8,-3.6)),(2.2-v)/5.8,0.95,1.5,3.3,mat="roof")
        s.win(((-7.8,2.2),(-7.8,-3.6)),(2.2-v)/5.8,0.95,3.9,5.55,mat="roof")
    s.win(((7.8,-3.6),(7.8,2.2)),0.5,0.85,6.6,8.2,mat="roof")
    s.win(((-7.8,2.2),(-7.8,-3.6)),0.5,0.85,6.6,8.2,mat="roof")
    for u in (-5,0,5):
        s.win(((-7.8,4.6),(7.8,4.6)),(u+7.8)/15.6,0.95,1.5,3.2,mat="roof")
    # mammoth central brick chimney, pilastered cap, flue pots
    s.box(-1.35,1.35,-1.7,0.7,4.6,9.85,mat="accent")
    for uu in (-1.35,1.35):
        for vv in (-1.7,0.7): s.box(uu-0.2,uu+0.2,vv-0.2,vv+0.2,7.8,9.85,mat="accent")
    s.box(-1.55,1.55,-1.9,0.9,9.85,10.12,mat="accent"); s.box(-1.42,1.42,-1.77,0.77,10.12,10.3,mat="trim")
    for uu in (-0.65,0.65): s.cyl(uu,-0.5,0.3,10.3,10.45,mat="accent",seg=10)
    # ==MAT==
    # huge plaster coved cornice, front only: stepped cove profile
    s.box(-7.8,7.8,-3.88,-3.55,5.02,5.82,mat="trim")
    for hh,off in ((5.06,0.34),(5.32,0.27),(5.56,0.19)):
        s.seg((7.8,-3.6),(-7.8,-3.6),hh,hh+0.24,"trim",off=off)
    s.seg((-7.8,2.2),(7.8,2.2),5.5,5.8,"trim",off=0.08)
    for uu in (-5,0,5): s.win(((-7.8,4.6),(7.8,4.6)),(uu+7.8)/15.6,0.95,3.6,4.25,mat="roof")
    s.win(((-7.8,4.6),(7.8,4.6)),0.5,1.15,0.55,3.1,"door")  # lean-to rear door (inferred, labelled README,mat="roof")
    s.band(-7.8,7.8,-3.6,4.6,0,0.55,mat="roof",off=0.14)  # stone-grey foundation

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8m/total 9.8m from documented stories/form; see README.',photo_credit="NRHP nomination Text/Photos (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
                    texture_from_stage=5,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()

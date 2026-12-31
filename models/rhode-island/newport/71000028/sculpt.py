#!/usr/bin/env python3
"""Whitehorne, Samuel, House (71000028), Newport, Newport County, RI.
Evidence: Nomination: 'large brick mansion of 1810-1811... house is 46 feet square, three storeys high above a stone foundation; it has a low-pitched hip roof surmounted by a plain, handsome mid-XIX-Century cupola'; clean brick walls, no belt courses/pilasters, openings capped by simple brick arches; 'fanlight and sidelights of the main doorway, round-headed windows at second-floor front and rear and a bull's-eye one in the centre of the third-floor front'; modillion cornice; 'formal, symmetrical five-bay facade'; corner site close to sidewalks, faced waterfront across Thames Street. Photo 1 detail west entrance: fanlight, sidelights, stone steps, round-headed window above door.
Match: Chosen c5e81ae6 v2 score 90.0 point-in-footprint, area 212.8m2 (46ft sq = 197m2, close). Identity confident.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import json, sys
from pathlib import Path
REF="71000028"; NAME="Whitehorne, Samuel, House"; GERS="c5e81ae6-3c1b-4f88-9455-8867f191dd0b"
ANG=4; EAVE=10.4; TOTAL=15.0
WALL=[0.55, 0.3, 0.23]; ROOF=[0.32, 0.33, 0.36]; ACCENT=[0.14, 0.16, 0.2]; TRIM=[0.8, 0.74, 0.66]; TEXTURE="brick"
ANCHOR=(-71.31429760, 41.48201260)
FOOTPRINTS=[
 {'gersId': 'c5e81ae6-3c1b-4f88-9455-8867f191dd0b', 'version': 2, 'outline': [[-71.3142156, 41.4820832], [-71.314392, 41.4820739], [-71.3143796, 41.481942], [-71.3142032, 41.4819513], [-71.3142156, 41.4820832]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000050000002779bf1b1cd451c0bbf9fce6b4bd4440f0879fff1ed451c0aa60f998b4bd4440e4219dcb1ed451c0cf488446b0bd44401b13bde71bd451c0e1e18794b0bd44402779bf1b1cd451c0bbf9fce6b4bd4440",-71.31429760,41.48201260)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.1])
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing

    s.walls(-7,7,-7,7,0,10.4); s.roof_hip(-7,7,-7,7,10.4,12.6,4.6)
    s.walls(-1.7,1.7,-1.7,1.7,12.2,14.2,mat="trim"); s.roof_hip(-1.7,1.7,-1.7,1.7,14.2,15.1,1.2)
 
    # stage-2 identity/openings

    # west front five bays: door centre fanlight/sidelights, round-head 2nd, bullseye 3rd
    s.win(((-7,-7),(-7,7)),0.5,1.25,0.55,3.0,"door"); s.win(((-7,-7),(-7,7)),0.5,1.9,3.05,3.85,"arch")
    for v in (-1.15,1.15): s.win(((-7,-7),(-7,7)),(v+7)/14,0.5,0.7,3.0)
    s.steps(((-7,-7),(-7,7)),0.5,w=2.6,top=0.55,n=4)
    for v in (-5.2,-2.6,2.6,5.2):
        s.win(((-7,-7),(-7,7)),(v+7)/14,1.15,1.1,3.3); s.win(((-7,-7),(-7,7)),(v+7)/14,1.15,7.6,9.7)
    for v in (-5.2,-2.6,0,2.6,5.2): s.win(((-7,-7),(-7,7)),(v+7)/14,1.2,4.3,6.9,"arch")
    s.win(((-7,-7),(-7,7)),0.5,1.05,8.0,9.05,"disc")
    # east rear round-head 2nd, other floors regular; north/south 4 bays
    for v in (-5.2,-2.6,0,2.6,5.2):
        s.win(((7,7),(7,-7)),(7-v)/14,1.15,1.1,3.3); s.win(((7,7),(7,-7)),(7-v)/14,1.2,4.3,6.9,"arch"); s.win(((7,7),(7,-7)),(7-v)/14,1.15,7.6,9.7)
    for u in (-4.8,-1.6,1.6,4.8):
        for h0,h1 in ((1.1,3.3),(4.3,6.7),(7.6,9.7)):
            s.win(((-7,7),(7,7)),(u+7)/14,1.15,h0,h1); s.win(((7,-7),(-7,-7)),(7-u)/14,1.15,h0,h1)
    for a in (0,90,180,270):
        import math as _m; u=1.72*_m.cos(_m.radians(a)); v=1.72*_m.sin(_m.radians(a))
        s.win(((u-0.7*_m.sin(_m.radians(a)),v+0.7*_m.cos(_m.radians(a))),(u+0.7*_m.sin(_m.radians(a)),v-0.7*_m.cos(_m.radians(a)))),0.5,0.85,12.55,13.95,"arch")
 
    # stage-3 materials/refinement

    s.band(-7,7,-7,7,0,0.8,mat="trim",off=0.14)  # stone foundation
    s.band(-7,7,-7,7,10.05,10.42,mat="trim",off=0.2)  # modillion cornice band
    s.brackets(((-7,7),(7,7)),10.05,n=14); s.brackets(((7,-7),(-7,-7)),10.05,n=14); s.brackets(((-7,-7),(-7,7)),10.05,n=14)
    s.chimney(-4.5,0,11.2,13.2,w=0.85,mat="wall"); s.chimney(4.5,0,11.2,13.2,w=0.85,mat="wall")
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Three storeys eave 10.4m, low hip to 12.6m, cupola to 15m; 46ft-square plan per text vs 15.7x15.6m footprint.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,
                    texture_from_stage=3,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; dd=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in dd["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(dd,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()

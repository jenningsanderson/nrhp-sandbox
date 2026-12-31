#!/usr/bin/env python3
"""Waterman Tavern (74000040), Coventry, Kent County, RI.
Evidence: 2.5-storey five-bay mid-18th-c. farmhouse, fieldstone foundation, gable roof, centre brick chimney; narrow clapboards front/south, wider rear, shingles on gable ends.
Evidence: Main cornice projects as individual moulded cornices over five second-storey facade windows; side windows splayed lintels all three stories; rear windows extremely narrow; central doorway five-light transom, eight-panel door; NE one-storey gabled ell and west garage (not in matched footprint, not modelled).
Evidence: Photo from SW: white clapboard south front, dark shingled west gable, black shutters, white-painted chimney, door hood.
Match: Chosen db09c3b2 score 59.0 dist 6.0m area 119.3m2 name-sim 1.00 'Waterman Tavern' (>=34), rect 14.0x8.8m = main block only. Identity: certain.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="74000040"; NAME="Waterman Tavern"; GERS="db09c3b2-a171-46d9-b2a5-7c37eeb0eee2"
ANG=2; EAVE=6.2; TOTAL=9.3
WALL=[0.93, 0.91, 0.86]; ROOF=[0.24, 0.23, 0.22]; ACCENT=[0.12, 0.12, 0.13]; TEXTURE="clapboard"
ANCHOR=(-71.659649025, 41.7194804)
FOOTPRINTS=[
 {'gersId': 'db09c3b2-a171-46d9-b2a5-7c37eeb0eee2', 'version': 1, 'outline': [[-71.6597349, 41.7195168], [-71.6597304, 41.7194386], [-71.6595631, 41.719444], [-71.6595677, 41.7195222], [-71.6597349, 41.7195168]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e9e1ba1839ea51c01776622019dc4440540bdb0539ea51c0713d659016dc44407f09264836ea51c0d7a6b1bd16dc4440de3f715b36ea51c07cdfae4d19dc4440e9e1ba1839ea51c01776622019dc4440",-71.659649025,41.7194804)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(-7.0,7.0,-4.4,4.4,0,6.2); s.roof_gable(-7.0,7.0,-4.4,4.4,6.2,9.3,axis="u")
    # stage-2 identity/openings
    for u in (-5.4,-2.7,0.0,2.7,5.4):
        s.win(((-7.0,-4.4),(7.0,-4.4)),(u+7.0)/14.0,0.95,3.9,5.9)
        if u!=0.0:
            s.win(((-7.0,-4.4),(7.0,-4.4)),(u+7.0)/14.0,0.95,1.0,3.0)
            for du in (-0.82,0.82):
                s.box(u+du-0.23,u+du+0.23,-4.58,-4.42,1.0,3.0,mat="accent"); s.box(u+du-0.23,u+du+0.23,-4.58,-4.42,3.9,5.9,mat="accent")
        s.box(u-0.7,u+0.7,-4.62,-4.38,5.9,6.15,mat="trim")
    s.win(((-7.0,-4.4),(7.0,-4.4)),0.5,1.25,0.1,3.0,"door")
    s.box(-0.85,0.85,-4.85,-4.35,3.05,3.3,mat="trim")
    for v in (-2.2,2.2):
        for seg,t in (((-7.0,4.4),(-7.0,-4.4)),(4.4-v)/8.8),(((7.0,-4.4),(7.0,4.4)),(v+4.4)/8.8):
            s.win(seg,t,0.9,1.0,3.0); s.win(seg,t,0.9,3.9,5.9)
    s.win(((-7.0,4.4),(-7.0,-4.4)),0.5,0.75,6.9,8.2); s.win(((7.0,-4.4),(7.0,4.4)),0.5,0.75,6.9,8.2)
    for u in (-5.0,-2.5,0.0,2.5,5.0):
        s.win(((7.0,4.4),(-7.0,4.4)),(7.0-u)/14.0,0.55,3.9,5.9)
        if u!=0.0: s.win(((7.0,4.4),(-7.0,4.4)),(7.0-u)/14.0,0.55,1.0,3.0)
    s.chimney(0.0,0.0,7.5,10.2,w=1.3,mat="wall")
    # stage-3 materials/refinement
    s.band(-7.0,7.0,-4.4,4.4,6.0,6.25,mat="trim",off=0.09)
    s.band(-7.0,7.0,-4.4,4.4,0,0.45,mat="accent",off=0.06)
    s.box(-7.08,-6.92,-4.4,4.4,0,6.2,mat="accent")  # dark shingled west gable end (thin overlay)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m ridge 9.3m from 2.5 storeys/photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    import json as _j
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL+[1]
    _p.write_text(_j.dumps(_d,separators=(",",":")))
if __name__=="__main__":
    main()

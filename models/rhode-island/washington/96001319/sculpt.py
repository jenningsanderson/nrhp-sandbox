#!/usr/bin/env python3
"""Cottrell House (96001319), South Kingstown, Washington County, RI.
Evidence: Cottrell House c.1790 Federal: 5-by-3 bay 2.5-story flank-gable brick center-chimney farmhouse facing NE, 2-by-2 bay 2-story end-gable rear (SW) ell, stone foundation, vinyl over clapboard, wood cornice/eaves/returns, asphalt roof, center 8-panel door Doric pilasters segmental fanlight pediment modillions granite step, 6/6 sash main, 2/1 ell, enclosed hipped porch NW ell, rectangular bay window at main/ell junction. Photo1 view SW of facade: white main+ell, center chimney, bay window. Barn SW, 4-bay garage NW (not modelled).
Match: REASSIGNED outside top candidates: top-2 4496f400/f243e33d are 492/556m2 SW barn-complex rectangles (polygon-overlap only, 128/150m from parcel point) rejected as barns. Chosen f3d464e8 v2 area173m2 h5.9 at published coords 41.49222,-71.56472 (house), NE of barn, SE of fa95577d NW garage rectangle, L-shape main+rear ell convergent. Identity held/provisional.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -35 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials; stage-5 judge fix (candidate)."""
import json, sys
from pathlib import Path
REF="96001319"; NAME="Cottrell House"; GERS="f3d464e8-3fea-4dce-8c35-e03f3e9bc900"
ANG=-35; EAVE=6.2; TOTAL=9.0
WALL=[0.94, 0.93, 0.90]; ROOF=[0.32, 0.31, 0.30]; ACCENT=[0.36, 0.20, 0.16]; TRIM=[0.97, 0.96, 0.93]; TEXTURE="clapboard"
ANCHOR=(-71.56461581, 41.49221911)
FOOTPRINTS=[
 {'gersId': 'f3d464e8-3fea-4dce-8c35-e03f3e9bc900', 'version': 2, 'outline': [[-71.56449, 41.4922682], [-71.5646182, 41.4923084], [-71.5646614, 41.4922313], [-71.5646826, 41.4922379], [-71.5647167, 41.492177], [-71.5646243, 41.492148], [-71.5645951, 41.4922], [-71.5645382, 41.4921821], [-71.56449, 41.4922682]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000009000000d23aaa9a20e451c02eeef5a402bf44407dee5fb422e451c0e6c52ef603bf44401294916923e451c0a6c86b6f01bf4440b2e77cc223e451c0052dc9a601bf44405380835124e451c0f46beba7ffbe4440b9c1f5cd22e451c05a65a6b4febe4440d77e7c5322e451c0ac8bdb6800bf4440ef95d46421e451c09b96b3d2ffbe4440d23aaa9a20e451c02eeef5a402bf4440",-71.56461581,41.49221911)
T,_th=uv_transform(ANG)
# stage-5: segment long walls (~0.9 m panels) and offset opening
# planes proud of walls so openings survive painter triangulation
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th)
    # main block u NW-SE facade, v NE facade(+); ell rear SW. Stage-5 judge fix.
    s.walls(-5.6,5.6,-0.5,7.5,0,6.2); s.roof_gable(-5.6,5.6,-0.5,7.5,6.2,9.0,axis="u",over=0.32)
    s.walls(-3.2,2.8,-7.5,-0.5,0,5.4); s.roof_gable(-3.2,2.8,-7.5,-0.5,5.4,7.6,axis="v",over=0.22)
    s.walls(-5.2,-3.2,-4.5,-0.5,0,3.0); s.roof_hip(-5.2,-3.2,-4.5,-0.5,3.0,3.9,0.8)  # enclosed porch NW ell
    # 5-bay NE facade: upper all five, ground four + centre door (bay window right of door)
    for u in (-4.4,-2.2,0,2.2,4.4):
        s.win(((-5.6,7.5),(5.6,7.5)),(u+5.6)/11.2,0.95,4.0,5.9)
    for u in (-4.4,-2.2,4.65):
        s.win(((-5.6,7.5),(5.6,7.5)),(u+5.6)/11.2,0.95,1.2,3.4)
    # centre door: Doric pilasters, segmental fanlight, modillion pediment, granite step
    s.win(((-5.6,7.5),(5.6,7.5)),0.5,1.15,0.35,2.75)
    s.win(((-5.6,7.5),(5.6,7.5)),0.5,1.45,2.82,3.42,"arch")
    for u in (-0.88,0.88):
        s.box(u-0.14,u+0.14,7.5,7.78,0.35,3.5,mat="trim")
        s.box(u-0.2,u+0.2,7.5,7.84,3.32,3.52,mat="trim")
    s.box(-1.18,1.18,7.5,7.92,3.52,3.74,mat="trim")
    for u in (-0.95,-0.55,-0.18,0.18,0.55,0.95):
        s.box(u-0.07,u+0.07,7.78,7.94,3.36,3.54,mat="trim")
    s.box(-0.95,0.95,7.5,8.15,0,0.34,mat="roof")
    # rectangular bay window projecting from facade near main/ell junction side (photo 1)
    s.box(1.6,3.8,7.5,8.35,0.65,3.15,mat="wall"); s.roof_hip(1.6,3.8,7.5,8.35,3.15,3.78,0.55)
    for t in (0.22,0.5,0.78):
        s.win(((1.6,8.35),(3.8,8.35)),t,0.55,0.95,2.9)
    s.win(((3.8,7.5),(3.8,8.35)),0.5,0.5,0.95,2.9); s.win(((1.6,8.35),(1.6,7.5)),0.5,0.5,0.95,2.9)
    # 3-bay gable sides + attic lights
    for v in (2.0,5.0):
        s.win(((5.6,-0.5),(5.6,7.5)),(v+0.5)/8,0.95,1.2,3.4); s.win(((5.6,-0.5),(5.6,7.5)),(v+0.5)/8,0.95,4.0,5.9)
        s.win(((-5.6,7.5),(-5.6,-0.5)),(7.5-v)/8,0.95,1.2,3.4); s.win(((-5.6,7.5),(-5.6,-0.5)),(7.5-v)/8,0.95,4.0,5.9)
    s.win(((5.6,-0.5),(5.6,7.5)),0.5,0.7,6.7,7.9); s.win(((-5.6,7.5),(-5.6,-0.5)),0.5,0.7,6.7,7.9)
    # rear main elevation either side of ell
    for u in (-4.6,4.6):
        s.win(((5.6,-0.5),(-5.6,-0.5)),(5.6-u)/11.2,0.95,1.2,3.4)
        s.win(((5.6,-0.5),(-5.6,-0.5)),(5.6-u)/11.2,0.95,4.0,5.9)
    # ell: end elevation and both long elevations (2/1 sash), no blank wall
    for u in (-1.8,1.2):
        s.win(((-3.2,-7.5),(2.8,-7.5)),(u+3.2)/6,0.9,1.1,3.0); s.win(((-3.2,-7.5),(2.8,-7.5)),(u+3.2)/6,0.9,3.7,5.2)
    for v in (-5.8,-2.8):
        s.win(((2.8,-7.5),(2.8,-0.5)),(v+7.5)/7,0.9,1.1,3.0); s.win(((2.8,-7.5),(2.8,-0.5)),(v+7.5)/7,0.9,3.7,5.2)
    s.win(((-3.2,-0.5),(-3.2,-7.5)),0.86,0.9,1.1,3.0)
    for v in (-6.0,-3.5):
        s.win(((-3.2,-0.5),(-3.2,-7.5)),(-0.5-v)/7,0.9,3.7,5.2)
    # enclosed porch 6/2 windows
    for t in (0.3,0.7):
        s.win(((-5.2,-0.5),(-5.2,-4.5)),t,0.85,0.9,2.6)
    s.win(((-5.2,-4.5),(-3.2,-4.5)),0.5,0.85,0.9,2.6)
    # centre chimney seated on ridge (v=3.5), full brick stack clear of slopes, cap
    s.chimney(0,3.5,7.6,10.55,w=1.3,mat="accent")
    s.box(-0.78,0.78,2.72,4.28,10.38,10.62,mat="accent")
    # white cornice band; rough-stone foundation (roof-grey, not red-brown)
    s.band(-5.6,5.6,-0.5,7.5,5.9,6.25,mat="trim",off=0.1)
    s.band(-5.6,5.6,-0.5,7.5,0,0.5,mat="roof",off=0.07)
    s.band(-3.2,2.8,-7.5,-0.5,0,0.45,mat="roof",off=0.07)
    s.band(-5.2,-3.2,-4.5,-0.5,0,0.4,mat="roof",off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 9.0m 2.5-story Federal photo; Overture h5.9 is eave-ish, rejected as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: explicit base colours in glTF (wall texture near-white pattern
    # multiplied by WALL factor; trim/accent/roof factors set verbatim)
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
                    texture_from_stage=5,wall_color_from_stage=5)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""St. Columba's, the Berkeley Memorial Chapel (100007963), Middletown, Newport County, RI.
Evidence: 1884-86 Wilson Eyre English Gothic Revival stone chapel; nave 'approximately 65 feet long by 24 feet wide', chancel 25x18ft east, shed ells north of chancel (sacristy/organ), schist+granite random bond pinkish-brown mortar, slate steep gable, buttresses delineating four nave bays (diagonal at corners), gabled bell cote west with pointed-arch bell opening, brownstone cross east gable, south-west gable porch, four pointed-arch stained windows each nave side, large west window, triple lancet east chancel.
Match: Chosen 1b8b355f v4 score90 point-in-footprint area213.2m2 (26.8x8.0m plan matches nave+chancel).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -15 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials (candidate)."""
import json, sys
from pathlib import Path
REF="100007963"; NAME="St. Columba's, the Berkeley Memorial Chapel"; GERS="1b8b355f-ee01-44c2-982c-f7db15b679a7"
ANG=-15; EAVE=4.6; TOTAL=11.4
WALL=[0.42, 0.33, 0.28]; ROOF=[0.38, 0.42, 0.46]; ACCENT=[0.2, 0.28, 0.42]; TRIM=[0.55, 0.42, 0.34]; TEXTURE="stone"
ANCHOR=(-71.24209155, 41.50709600)
FOOTPRINTS=[
 {'gersId': '1b8b355f-ee01-44c2-982c-f7db15b679a7', 'version': 4, 'outline': [[-71.2422596, 41.5070926], [-71.241949, 41.5070292], [-71.2419235, 41.5070994], [-71.2422341, 41.5071628], [-71.2422596, 41.5070926]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000500000017c9682e81cf51c095850a69e8c044403293a8177ccf51c0fb0e3455e6c044409128b4ac7bcf51c01e6915a2e8c04440775e74c380cf51c0b8dfebb5eac0444017c9682e81cf51c095850a69e8c04440",-71.24209155,41.50709600)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th, gable_panel_step=1.4)

    # u east to chancel, v north
    s.walls(-13,6.8,-3.7,3.7,0,4.6); s.roof_gable(-13,6.8,-3.7,3.7,4.6,8.6,axis="u",over=0.25)
    s.walls(6.8,13.2,-2.8,2.8,0,4.2); s.roof_gable(6.8,13.2,-2.8,2.8,4.2,7.4,axis="u",over=0.25)
    s.walls(6.8,13.2,2.8,5.2,0,3.2); s.roof_shed_v(6.8,13.2,2.8,5.2,4.0,3.2)
    s.walls(-12.6,-9.4,-6.2,-3.7,0,3.1); s.roof_gable(-12.6,-9.4,-6.2,-3.7,3.1,4.9,axis="v",over=0.2)
    # ==IDENT==
    for u in (-8.5,-3.5,1.5,5.2):
        s.win(((-13,-3.7),(6.8,-3.7)),(u+13)/19.8,1.15,1.5,4.1,"gothic")
        s.win(((6.8,3.7),(-13,3.7)),(6.8-u)/19.8,1.15,1.5,4.1,"gothic")
    for u in (-11,-6,-1,3.5,6.6):
        s.box(u-0.35,u+0.35,-4.25,-3.6,0,4.4,mat="wall"); s.box(u-0.35,u+0.35,3.6,4.25,0,4.4,mat="wall")
    s.win(((-13,3.7),(-13,-3.7)),0.5,1.9,1.4,5.2,"gothic")
    for dv,w,h1 in ((-1.5,0.95,4.6),(0,1.25,5.6),(1.5,0.95,4.6)):
        s.win(((13.2,-2.8),(13.2,2.8)),(dv+2.8)/5.6,w,1.4,h1,"gothic")
    for u in (8.6,10,11.4): s.win(((6.8,-2.8),(13.2,-2.8)),(u-6.8)/6.4,0.8,1.8,3.8,"gothic")
    s.win(((-12.6,-6.2),(-9.4,-6.2)),0.5,1.35,0.35,2.9,"gothic")
    s.box(-13.55,-12.35,-0.85,0.85,6.2,10.2,mat="wall")
    s.win(((-13.55,0.85),(-13.55,-0.85)),0.5,0.95,8.2,10.0,"gothic")
    s.pyramid(-12.95,0,0.85,1.05,10.2,11.4)
    s.box(6.65,6.95,-0.14,0.14,8.5,9.7,mat="trim"); s.box(6.65,6.95,-0.55,0.55,9.15,9.42,mat="trim")
    s.chimney(8.2,4.2,3.2,5.4,w=0.7,mat="wall")
    # ==MAT==
    s.band(-13,6.8,-3.7,3.7,0,0.55,mat="trim",off=0.13)
    s.band(6.8,13.2,-2.8,2.8,0,0.55,mat="trim",off=0.13)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/total 11.4m from documented stories/form; see README.',photo_credit="NRHP nomination Text/Photos (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,
                    texture_from_stage=3,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()

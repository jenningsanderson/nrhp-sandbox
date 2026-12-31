#!/usr/bin/env python3
"""Red House (96001323), South Kingstown, Washington County, RI.
Evidence: Red House c.1732 Colonial: 2.5-story 4-by-2 bay flank-gable faces south, off-center brick chimney corbelled cap, end-gable kitchen ell 1 bay wide 2 deep 1 story rear north east end, side-gable 1-bay mudroom 1991-92 north end west elevation of ell, wood clapboard (red, name/photo) cornice returns simple trim wood-shingle roof granite-block foundation, ledged door off-center south plain surround splayed lintel granite step, 12/12 sash projecting frames second-floor windows framed into cornice, triple window modern grouping. Photo1 rear/north: steep roof, two chimneys, ell/mudroom foreground.
Match: Chosen fdb0e72b v2 score115 point-in-footprint name-sim 1.00 Red House area161.1m2 L-shape main+rear ell. Identity confident but held per batch publishable false. Neighbour 76e3fa93 west rejected.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials; stage-5 judge fix (candidate)."""
import json, sys
from pathlib import Path
REF="96001323"; NAME="Red House"; GERS="fdb0e72b-4163-4b18-a5f0-386b0b52281c"
ANG=0; EAVE=5.4; TOTAL=8.6
WALL=[0.60, 0.26, 0.20]; ROOF=[0.45, 0.40, 0.34]; ACCENT=[0.22, 0.17, 0.15]; TRIM=[0.96, 0.94, 0.90]; TEXTURE="clapboard"
ANCHOR=(-71.57026220, 41.40079842)
FOOTPRINTS=[
 {'gersId': 'fdb0e72b-4163-4b18-a5f0-386b0b52281c', 'version': 2, 'outline': [[-71.5702609, 41.400757], [-71.5702606, 41.4007381], [-71.5701724, 41.4007391], [-71.570175, 41.4008671], [-71.5702721, 41.400866], [-71.5702714, 41.4008324], [-71.5703434, 41.4008316], [-71.5703418, 41.4007561], [-71.5702609, 41.400757]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000900000000ec92277fe451c0505260014cb34440a1cc50267fe451c06ee1d4624bb344403dc560b47de451c03f5d386b4bb34440cc7f48bf7de451c06c45f69c4fb344408fd48c567fe451c0070abc934fb3444006369d537fe451c0ae96e0794eb34440539f9a8180e451c0079a2a734eb34440aca2e47a80e451c01596d3f94bb3444000ec92277fe451c0505260014cb34440",-71.57026220,41.40079842)
T,_th=uv_transform(ANG)
# stage-5: segment long walls (~0.9 m panels) and offset opening
# planes proud of walls so openings survive painter triangulation
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th)
    # u west(-) east(+), v south facade(-) north rear(+); footprint main south, ell NE
    # Stage-5 judge fix: red clapboard identity, proud dark glazing, white frames.
    s.walls(-6.6,7.3,-4.7,3.7,0,5.4); s.roof_gable(-6.6,7.3,-4.7,3.7,5.4,8.6,axis="u")
    s.walls(0.2,7.3,3.7,7.5,0,3.2); s.roof_gable(0.2,7.3,3.7,7.5,3.2,5.2,axis="v")  # kitchen ell NE rear
    s.walls(-2.8,0.2,3.7,6.2,0,3.0); s.roof_gable(-2.8,0.2,3.7,6.2,3.0,4.6,axis="u")  # mudroom, lower/narrower
    s.box(-0.05,0.45,3.55,7.55,3.05,3.3,mat="trim")  # valley/junction flashing ell-mudroom
    # south facade: 12/12 sash, projecting frames/sills, heads into cornice,
    # triple-window grouping at east ground bay (location inferred, see README)
    for u in (-5.0,-1.8,2.6):
        s.win(((-6.6,-4.7),(7.3,-4.7)),(u+6.6)/13.9,0.95,1.1,3.2)
        s.box(u-0.62,u+0.62,-4.92,-4.68,0.92,1.1,mat="trim")
    for u in (4.85,5.6,6.35):
        s.win(((-6.6,-4.7),(7.3,-4.7)),(u+6.6)/13.9,0.58,1.1,3.2)
    s.box(4.15,7.05,-4.92,-4.68,0.92,1.1,mat="trim")
    for u in (-5.0,-1.8,2.6,5.6):
        s.win(((-6.6,-4.7),(7.3,-4.7)),(u+6.6)/13.9,0.95,3.85,5.38)
    # off-centre ledged door, plain surround, splayed lintel, granite step
    s.win(((-6.6,-4.7),(7.3,-4.7)),(0.4+6.6)/13.9,1.05,0.3,2.6)
    for u in (-0.28,1.08): s.box(u-0.11,u+0.11,-4.9,-4.68,0.3,2.72,mat="trim")
    s.box(-0.45,1.25,-4.95,-4.66,2.62,2.84,mat="trim")
    s.box(-0.28,1.08,-4.9,-4.68,2.84,3.0,mat="trim")
    s.box(-0.35,1.15,-5.35,-4.7,0,0.3,mat="roof")
    # gable sides + rear main elevation
    for v in (-4.0,0.5):
        s.win(((7.3,-4.7),(7.3,3.7)),(v+4.7)/8.4,0.95,1.1,3.2); s.win(((7.3,-4.7),(7.3,3.7)),(v+4.7)/8.4,0.95,3.85,5.38)
        s.win(((-6.6,3.7),(-6.6,-4.7)),(3.7-v)/8.4,0.95,1.1,3.2); s.win(((-6.6,3.7),(-6.6,-4.7)),(3.7-v)/8.4,0.95,3.85,5.38)
    s.win(((7.3,-4.7),(7.3,3.7)),0.5,0.75,6.1,7.3); s.win(((-6.6,3.7),(-6.6,-4.7)),0.5,0.75,6.1,7.3)
    for u in (-4.8,-1.6):
        s.win(((7.3,3.7),(-6.6,3.7)),(7.3-u)/13.9,0.95,1.1,3.2)
        s.win(((7.3,3.7),(-6.6,3.7)),(7.3-u)/13.9,0.95,3.85,5.38)
    # kitchen ell + mudroom openings on every face
    for u in (2.2,5.4): s.win(((0.2,7.5),(7.3,7.5)),(u-0.2)/7.1,0.95,1.0,2.7)
    for v in (4.6,6.6):
        s.win(((7.3,3.7),(7.3,7.5)),(v-3.7)/3.8,0.9,1.0,2.7)
    s.win(((0.2,7.5),(0.2,3.7)),0.72,0.9,1.0,2.7)
    s.win(((-2.8,6.2),(0.2,6.2)),0.5,0.9,1.0,2.55)
    s.win(((-2.8,3.7),(-2.8,6.2)),0.5,1.0,0.3,2.5)  # mudroom entrance, west face
    # brick chimneys (red wall material) with corbelled caps
    s.chimney(1.8,-1.4,7.2,9.55,w=1.15,mat="wall")
    s.box(1.05,2.55,-2.15,-0.65,9.28,9.52,mat="wall"); s.box(1.18,2.42,-2.02,-0.78,9.52,9.7,mat="wall")
    s.chimney(3.8,3.9,4.0,6.15,w=0.85,mat="wall")
    s.box(3.28,4.32,3.38,4.42,5.9,6.12,mat="wall"); s.box(3.38,4.22,3.48,4.32,6.12,6.28,mat="wall")
    # cornice + returns at gable ends; granite-block foundation (roof-grey)
    s.band(-6.6,7.3,-4.7,3.7,5.28,5.56,mat="trim",off=0.1)
    for u in (-6.6,7.3):
        for v in (-4.7,3.7):
            s.box(u-0.16,u+0.16,v-0.55 if v>0 else v,v if v>0 else v+0.55,5.02,5.3,mat="trim")
    s.band(-6.6,7.3,-4.7,3.7,0,0.5,mat="roof",off=0.08)
    s.band(0.2,7.3,3.7,7.5,0,0.45,mat="roof",off=0.07)
    s.band(-2.8,0.2,3.7,6.2,0,0.45,mat="roof",off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4m/ridge 8.6m 2.5-story steep flank-gable photo; Overture h4.6 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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

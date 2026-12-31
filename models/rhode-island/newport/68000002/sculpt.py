#!/usr/bin/env python3
"""Chateau-sur-Mer (68000002), Newport, Newport County, RI.
Evidence: Nomination: buff Fall River granite, 'rock-faced ashlar walls', 'high mansard roof' with bold metal crest ornament, remodelled/enlarged after 1870 by Hunt, attendant lodge/stable separate. Photos (west front): 3-story main block, tall square tower at north-west with mansard cap and dormer, arched entrance, side porch/veranda south, mansard dormers, chimneys, bay window.
Match: confident score 73.4 dist 16.3 m, name 'Chateau-sur-Mer Mansion', polygon-overlap 1.00, area 811.2 m2 mansion plan; lodge/stable excluded (one-of-several)
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement."""
import json, sys
from pathlib import Path
REF="68000002"; NAME="Chateau-sur-Mer"; GERS="cfd1988a-6e50-47a4-bc9d-978dda8c1371"
ANG=8; EAVE=11.5; TOTAL=18.5
WALL=[0.72, 0.62, 0.48]; ROOF=[0.3, 0.3, 0.34]; ACCENT=[0.11, 0.13, 0.17]; TRIM=[0.82, 0.74, 0.6]; TEXTURE="ashlar"
ANCHOR=(-71.30535401, 41.47124579)
FOOTPRINTS=[
 {'gersId': 'cfd1988a-6e50-47a4-bc9d-978dda8c1371', 'version': 2, 'outline': [[-71.3055154, 41.4712306], [-71.3055058, 41.4711805], [-71.305484, 41.4711829], [-71.3054646, 41.4710808], [-71.3051824, 41.471111], [-71.3052026, 41.4712165], [-71.3051372, 41.4712235], [-71.3051566, 41.471325], [-71.305178, 41.4713227], [-71.3051923, 41.4713975], [-71.3054796, 41.4713667], [-71.3054644, 41.4712871], [-71.3055014, 41.4712832], [-71.3054919, 41.4712331], [-71.3055154, 41.4712306]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000f00000029db76908dd351c0eeefc74851bc444041ef32688dd351c0a80183a44fbc4440e25cc30c8dd351c09cf7a4b84fbc44407cc564bb8cd351c003e32a604cbc444026d4c21b88d351c097e4805d4dbc4440de697c7088d351c0f46a80d250bc4440c1b22d5e87d351c0a7cd380d51bc4440264a8caf87d351c0c364aa6054bc44405b5d4e0988d351c0642e5f4d54bc44406ddf484588d351c045f5d6c056bc444017e64efa8cd351c0337678be55bc4440e8058eba8cd351c06ac3bc2253bc44407678be558dd351c0be93050253bc444059ece52d8dd351c077a5c05d51bc444029db76908dd351c0eeefc74851bc4440",-71.30535401,41.47124579)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5)
    def W(face,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(face,t,w,h0,h1,kind,mat=mat)
    # stage 1: footprint lock + massing
    s.walls(-13,9,-13,11,0,11.5)              # main granite block
    s.roof_hip(-13,9,-13,11,11.5,15.6,5.2)    # high mansard (steep hip read)
    s.walls(-13.5,-6.5,4,12.5,0,15.2)         # NW tower
    s.roof_hip(-13.5,-6.5,4,12.5,15.2,18.5,2.8)
    s.walls(9,15,-8,4,0,8.6)                  # east/south-east wing inset in footprint
    s.roof_hip(9,15,-8,4,8.6,11.4,2.8)
    s.chimney(-2,-4,13.5,16.8,w=1.0,mat="wall"); s.chimney(4,6,13.5,16.6,w=1.0,mat="wall")
    # stage 2: identity / openings / signature features
    # west front (u=-13): arched entrance in tower base, regular tall windows
    s.win(((-13.5,12.5),(-13.5,4)),0.5,2.2,0.2,4.4,"arch",mat="trim")
    for v in (-9,-4,1):
        s.win(((-13,-13),(-13,11)),(v+13)/24,1.35,1.2,4.6)
        s.win(((-13,-13),(-13,11)),(v+13)/24,1.35,5.6,9.2)
    s.win(((-13.5,12.5),(-13.5,4)),0.5,1.5,6.2,9.6)
    s.win(((-13.5,12.5),(-13.5,4)),0.5,1.3,11.0,14.2)
    for u in (-9,-4,1,6):
        s.win(((u,-13),(u+0.01,-13)),0.5,0.1,0,0.1) if False else None
        W(((-13,-13),(9,-13)),[(u+13)/22],1.35,1.2,4.6)
        W(((-13,-13),(9,-13)),[(u+13)/22],1.35,5.6,9.2)
        W(((9,11),(-13,11)),[(9-u)/22],1.35,1.2,4.6)
        W(((9,11),(-13,11)),[(9-u)/22],1.35,5.6,9.2)
    for v in (-5,0):
        W(((15,-8),(15,4)),[(v+8)/12],1.3,1.1,4.2); W(((15,-8),(15,4)),[(v+8)/12],1.3,5.2,8.0)
    # mansard dormers west + south, tower dormer
    for v in (-8,-2,3): s.dormer(-12.2,v,"W",11.7,w=1.25,h=1.9,depth=1.5)
    for u in (-8,-2,4): s.dormer(u,-12.2,"S",11.7,w=1.25,h=1.9,depth=1.5)
    s.dormer(-12.7,8.2,"W",15.4,w=1.3,h=2.0,depth=1.5)
    # south veranda/porch
    s.box(-6,4,-15.6,-13,3.9,4.25,mat="roof")
    for u in range(-6,5,2): s.column(u,-15.3,0,3.9,r=0.14,mat="trim")
    s.box(-6,4,-15.6,-13,0,0.35,mat="trim")
    # bay window south
    s.box(-1.8,1.8,-14.1,-12.9,0.4,5.4,mat="wall")
    W(((-1.8,-14.1),(1.8,-14.1)),[0.25,0.5,0.75],0.95,1.0,4.8)
    # stage 3: materials / refinement (explicit base colours in main)
    s.band(-13,9,-13,11,10.9,11.55,mat="trim",off=0.22)
    s.band(-13.5,-6.5,4,12.5,14.6,15.25,mat="trim",off=0.22)
    s.band(-13,9,-13,11,0,0.9,mat="trim",off=0.12)
    s.band(-13,9,-13,11,5.05,5.35,mat="trim",off=0.08)
    for u in (-10,-5,0,5): s.box(u-0.16,u+0.16,-13.22,-12.95,0.9,10.9,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3-story granite mansion + tower, high mansard; Overture h11.2 is eave-scale',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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

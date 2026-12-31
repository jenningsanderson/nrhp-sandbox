#!/usr/bin/env python3
"""Hunter House (68000003), Newport, Newport County, RI.
Evidence: Nomination: 'large two-and-one-half story frame and clapboard structure with a balustraded gambrel roof'; symmetrical rectangular windows front (land/east) and ends; round-headed stair window; 'Two dormers light the attic of the west side'; segmented pediment door. Photos: east front 5 bays, centre door, gambrel ends with attic windows, roof balustrade, chimneys.
Match: confident score 82.8 dist 12.2 m name-exact 'Hunter House', polygon-overlap 1.00, area 188.0 m2; nearer 53.8 m2 candidate rejected as outbuilding-scale
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement."""
import json, sys
from pathlib import Path
REF="68000003"; NAME="Hunter House"; GERS="1ed1e28c-2c5a-47f7-9e18-c3ffbc66d8e4"
ANG=-5; EAVE=7.6; TOTAL=10.8
WALL=[0.84, 0.78, 0.66]; ROOF=[0.42, 0.4, 0.38]; ACCENT=[0.1, 0.13, 0.17]; TRIM=[0.94, 0.92, 0.86]; TEXTURE="clapboard"
ANCHOR=(-71.32100370, 41.49252680)
FOOTPRINTS=[
 {'gersId': '1ed1e28c-2c5a-47f7-9e18-c3ffbc66d8e4', 'version': 3, 'outline': [[-71.3209303, 41.492595], [-71.3210942, 41.4925834], [-71.3210771, 41.4924586], [-71.3209132, 41.4924702], [-71.3209303, 41.492595]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000005000000e9b23d1f8ad451c029965b5a0dbf4440dcfbafce8cd451c0b8c60cf90cbf4440a6fff6868cd451c025d126e208bf4440b4b684d789d451c096a0754309bf4440e9b23d1f8ad451c029965b5a0dbf4440",-71.32100370,41.49252680)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5)
    def W(face,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(face,t,w,h0,h1,kind,mat=mat)
    # stage 1: footprint lock + massing
    s.walls(-6.8,6.8,-6.9,6.9,0,7.6)
    # gambrel: steep lower slopes + shallow upper roof, ridge along v
    s.roof_shed_u(-6.8,-3.4,-6.9,6.9,7.6,9.7)
    s.roof_shed_u(3.4,6.8,-6.9,6.9,9.7,7.6)
    s.roof_gable(-3.4,3.4,-6.9,6.9,9.7,10.8,axis="v",over=0.25)
    s.chimney(0,-4.6,9.8,12.0,w=0.95,mat="wall"); s.chimney(0,4.8,9.8,12.0,w=0.95,mat="wall")
    # stage 2: identity / openings / signature features
    # east front (u=6.8) 5 bays, centre door with segmented pediment
    for v in (-5.2,-2.6,2.6,5.2):
        W(((6.8,-6.9),(6.8,6.9)),[(v+6.9)/13.8],1.15,1.0,3.6)
        W(((6.8,-6.9),(6.8,6.9)),[(v+6.9)/13.8],1.15,4.5,7.0)
    W(((6.8,-6.9),(6.8,6.9)),[0.5],1.15,4.5,7.0)
    s.win(((6.8,-6.9),(6.8,6.9)),0.5,1.35,0.15,3.35,"door",mat="trim")
    s.box(6.75,7.35,-1.15,1.15,3.45,3.85,mat="trim"); s.steps(((6.8,-6.9),(6.8,6.9)),0.5,w=2.2,top=0.35,n=3)
    # west water facade: asymmetric, round-head stair window, 2 dormers
    for v in (-4.6,-1.8,3.4):
        W(((-6.8,6.9),(-6.8,-6.9)),[(6.9-v)/13.8],1.15,1.0,3.6)
        W(((-6.8,6.9),(-6.8,-6.9)),[(6.9-v)/13.8],1.15,4.5,7.0)
    s.win(((-6.8,6.9),(-6.8,-6.9)),0.62,1.1,3.8,6.2,"arch")
    s.dormer(-5.6,-3.2,"W",8.15,w=1.15,h=1.55,depth=1.4)
    s.dormer(-5.6,3.2,"W",8.15,w=1.15,h=1.55,depth=1.4)
    # gambrel ends
    for face in [((-6.8,6.9),(6.8,6.9)),((6.8,-6.9),(-6.8,-6.9))]:
        W(face,[0.28,0.72],1.1,1.0,3.6); W(face,[0.28,0.72],1.1,4.5,7.0); W(face,[0.5],1.0,8.0,9.9)
    # stage 3: materials / refinement (explicit base colours in main)
    s.band(-6.8,6.8,-6.9,6.9,7.25,7.62,mat="trim",off=0.16)
    s.band(-6.8,6.8,-6.9,6.9,0,0.55,mat="trim",off=0.08)
    # balustraded roof walk along ridge
    s.rail(((-1.7,-6.2),(-1.7,6.2)),10.55,11.25,n=13); s.rail(((1.7,-6.2),(1.7,6.2)),10.55,11.25,n=13)
    s.rail(((-1.7,6.2),(1.7,6.2)),10.55,11.25,n=5); s.rail(((1.7,-6.2),(-1.7,-6.2)),10.55,11.25,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2.5-story frame house, gambrel roof; Overture h6.4 low',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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

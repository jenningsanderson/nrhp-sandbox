#!/usr/bin/env python3
"""Whitehall (70000016), Middletown, Newport County, RI.
Evidence: Nomination: timber and clapboard, 'two storeys in height, topped by a hipped and ridged roof', central chimney plan, pedimented doorway 'centred between two of its four first-floor windows', shed-roofed rear lean-to/kitchen ell. Photos: dark clapboard front, 4 first-floor windows, pediment door, hip roof, central chimney, long rear lean-to in pre-restoration west view.
Match: REASSIGNED: top candidate score 25.9 dist 14.1 m area 38.4 m2 is shed-scale, rejected; chosen named 'Whitehall Museum House' candidate score 14.5 dist 44.0 m area 170.3 m2, 13.8x14.8 m main+lean-to plan converges with nomination; provisional reassignment flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement."""
import json, sys
from pathlib import Path
REF="70000016"; NAME="Whitehall"; GERS="1cd1c80f-e039-4fd7-8882-c9b8e5643c4a"
ANG=4; EAVE=6.2; TOTAL=8.8
WALL=[0.42, 0.3, 0.2]; ROOF=[0.36, 0.33, 0.3]; ACCENT=[0.1, 0.13, 0.17]; TRIM=[0.9, 0.87, 0.8]; TEXTURE="clapboard"
ANCHOR=(-71.27110945, 41.51422497)
FOOTPRINTS=[
 {'gersId': '1cd1c80f-e039-4fd7-8882-c9b8e5643c4a', 'version': 1, 'outline': [[-71.271184, 41.5142156], [-71.2711911, 41.5142152], [-71.271186, 41.514156], [-71.2711109, 41.5141596], [-71.2710255, 41.5141637], [-71.2710306, 41.514223], [-71.2710363, 41.5142227], [-71.2710406, 41.5142733], [-71.2711037, 41.5142702], [-71.2711053, 41.5142897], [-71.27119, 41.5142857], [-71.271184, 41.5142156]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000c000000b4cc22145bd151c0e88b18d1d1c14440d75dea315bd151c0958dbdcdd1c144408448861c5bd151c0668522ddcfc14440b44588e159d151c0547655fbcfc1444073b8567b58d151c02a25ba1dd0c14440c7cdba9058d151c0eeec2b0fd2c14440d921a3a858d151c02faea70cd2c14440d938acba58d151c05e5a1eb5d3c14440c65455c359d151c058271d9bd3c144406d510bca59d151c0b715b13ed4c1444025404d2d5bd151c07626231dd4c14440b4cc22145bd151c0e88b18d1d1c14440",-71.27110945,41.51422497)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th)
    def W(face,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(face,t,w,h0,h1,kind,mat=mat)
    # stage 1: footprint lock + massing
    s.walls(-6.8,6.8,-7.2,-0.4,0,6.2)         # main hip-roofed house (south front)
    s.roof_hip(-6.8,6.8,-7.2,-0.4,6.2,8.8,3.2)
    s.walls(-6.4,6.2,-0.4,7.0,0,3.1)          # rear lean-to / kitchen ell
    s.roof_shed_v(-6.4,6.2,-0.4,7.0,5.6,3.1)
    s.chimney(0.6,-3.6,7.6,10.0,w=0.8,mat="wall")
    s.chimney(-4.8,5.6,3.4,6.4,w=0.85,mat="wall")
    # stage 2: identity / openings / signature features
    for u in (-5.0,-2.5,2.9,5.3):
        W(((-6.8,-7.2),(6.8,-7.2)),[(u+6.8)/13.6],1.1,0.95,3.35)
    for u in (-5.0,-2.5,0.2,2.9,5.3):
        W(((-6.8,-7.2),(6.8,-7.2)),[(u+6.8)/13.6],1.05,4.15,5.85)
    s.win(((-6.8,-7.2),(6.8,-7.2)),(0.2+6.8)/13.6,1.45,0.15,3.15,"door",mat="trim")
    s.pyramid(0.2,-7.75,1.35,0.55,3.25,4.05,mat="trim")
    s.steps(((-6.8,-7.2),(6.8,-7.2)),(0.2+6.8)/13.6,w=2.2,top=0.3,n=3)
    for face in [((-6.8,-7.2),(-6.8,7.0)),((6.8,7.0),(6.8,-7.2))]:
        W(face,[0.14,0.30],1.05,0.95,3.35); W(face,[0.14,0.30],1.0,4.15,5.85)
        W(face,[0.62,0.86],0.95,0.85,2.55)
    W(((6.2,7.0),(-6.4,7.0)),[0.25,0.55,0.82],0.95,0.85,2.7)
    # stage 3: materials / refinement (explicit base colours in main)
    s.band(-6.8,6.8,-7.2,-0.4,5.85,6.22,mat="trim",off=0.15)
    s.band(-6.8,6.8,-7.2,7.0,0,0.5,mat="trim",off=0.08)
    for u in (-5.0,-2.5,0.2,2.9,5.3):
        s.box(u-0.68,u+0.68,-7.38,-7.16,3.4,3.62,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2-story timber/clapboard, hipped roof + lean-to; no Overture height on named footprint',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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

#!/usr/bin/env python3
"""Brick Market (66000019), Newport, Newport County, RI.
Evidence: Nomination: 'three-story brick building with a low hipped roof'; 'first story is treated as an arcaded basement'; upper stories 'united by giant Ionic pilasters'; 'modillioned cornice with deep frieze'; alternating triangular/segmental pediments on second-story windows. Photos: south elevation 7-bay arcade, white pilasters, pedimented windows, low hip roof, end chimney.
Match: confident score 118.8, point-in-footprint, polygon-overlap 0.96, area 210.8 m2 (20.3x10.5 m plan matches 1761 market block)
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement;
stage-5 judge fix (3.50, openings 2.5): giant pilasters moved to between-window
positions (doubled at corners) so upper windows show full width, alternating
triangular/segmental pediments over 2nd-storey windows, deeper modillion
cornice/frieze. No GERS/footprint/anchor change."""
import json, sys
from pathlib import Path
REF="66000019"; NAME="Brick Market"; GERS="f9291090-c4a9-4572-a0e6-0592585c1e3b"
ANG=6; EAVE=10.6; TOTAL=12.4
WALL=[0.55, 0.28, 0.2]; ROOF=[0.35, 0.33, 0.32]; ACCENT=[0.1, 0.14, 0.18]; TRIM=[0.92, 0.9, 0.84]; TEXTURE="brick"
ANCHOR=(-71.31541575, 41.48991010)
FOOTPRINTS=[
 {'gersId': 'f9291090-c4a9-4572-a0e6-0592585c1e3b', 'version': 3, 'outline': [[-71.3153015, 41.4899672], [-71.3155437, 41.4899475], [-71.31553, 41.489853], [-71.3152878, 41.4898727], [-71.3153015, 41.4899672]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000050000004eb857e62dd451c06d0ec63eb7be44405efd33de31d451c0e4a08499b6be44400ababda431d451c07a6ccb80b3be4440fa74e1ac2dd451c003da0c26b4be44404eb857e62dd451c06d0ec63eb7be4440",-71.31541575,41.48991010)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th)
    def W(face,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(face,t,w,h0,h1,kind,mat=mat)
    # stage 1: footprint lock + massing
    s.walls(-10.1,10.1,-5.2,5.2,0,10.6)
    s.roof_hip(-10.1,10.1,-5.2,5.2,10.6,12.4,4.6)
    s.chimney(-8.6,0,11.2,13.4,w=0.9,mat="wall")
    # stage 2: identity / openings / signature features
    for face in [((-10.1,-5.2),(10.1,-5.2)),((10.1,5.2),(-10.1,5.2))]:
        W(face,[(i+0.5)/7 for i in range(7)],1.55,0.25,3.15,"arch")
        W(face,[(i+0.5)/7 for i in range(7)],1.15,4.35,6.85)
        W(face,[(i+0.5)/7 for i in range(7)],1.05,7.85,9.85)
    for face in [((10.1,-5.2),(10.1,5.2)),((-10.1,5.2),(-10.1,-5.2))]:
        W(face,[0.25,0.5,0.75],1.45,0.25,3.15,"arch")
        W(face,[0.25,0.5,0.75],1.1,4.35,6.85)
        W(face,[0.25,0.5,0.75],1.0,7.85,9.85)
    # stage 3: materials / refinement (explicit base colours in main)
    s.band(-10.1,10.1,-5.2,5.2,3.35,3.75,mat="trim",off=0.14)
    # stage 5: pilasters BETWEEN windows (bay centres are at +-8.66,+-5.77,
    # +-2.89,0), doubled at corners; pediments OVER 2nd-storey windows
    s.band(-10.1,10.1,-5.2,5.2,9.82,10.62,mat="trim",off=0.30)
    s.brackets(((-10.1,-5.55),(10.1,-5.55)),9.82,n=21)
    s.brackets(((10.1,5.55),(-10.1,5.55)),9.82,n=21)
    for u in (-10.02,-9.42,-7.21,-4.33,-1.44,1.44,4.33,7.21,9.42,10.02):
        s.box(u-0.27,u+0.27,-5.46,-5.16,3.7,9.85,mat="trim")
        s.box(u-0.27,u+0.27,5.16,5.46,3.7,9.85,mat="trim")
        s.box(u-0.36,u+0.36,-5.50,-5.14,9.45,9.85,mat="trim")  # Ionic capital
        s.box(u-0.36,u+0.36,5.14,5.50,9.45,9.85,mat="trim")
    for v in (-5.12,-4.55,-1.73,1.73,4.55,5.12):
        s.box(10.06,10.36,v-0.27,v+0.27,3.7,9.85,mat="trim")
        s.box(-10.36,-10.06,v-0.27,v+0.27,3.7,9.85,mat="trim")
    for i,u in enumerate([-8.66,-5.77,-2.89,0,2.89,5.77,8.66]):
        for vv in (-5.34,5.34):
            if i%2==0:  # triangular pediment
                s.pyramid(u,vv,0.82,0.20,6.88,7.38,mat="trim")
            else:       # segmental pediment (low arched cap)
                s.box(u-0.82,u+0.82,vv-0.20,vv+0.20,6.88,7.10,mat="trim")
                s.box(u-0.55,u+0.55,vv-0.20,vv+0.20,7.10,7.28,mat="trim")
    for i,v in enumerate((-3.45,0,3.45)):
        for uu in (-10.24,10.24):
            if i%2==0: s.pyramid(uu,v,0.20,0.82,6.88,7.38,mat="trim")
            else: s.box(uu-0.20,uu+0.20,v-0.82,v+0.82,6.88,7.14,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories from nomination/photo; Overture h5.5 rejected as too low',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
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

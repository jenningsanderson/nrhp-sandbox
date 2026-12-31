#!/usr/bin/env python3
"""Rogers, Joseph, House (72000031), Newport, Newport County, RI.
Evidence: c.1790 three-story five-bay clapboarded house on stone foundation, hipped roof, abuts Touro St sidewalk facing Washington Square north; 12/12 sash first/second stories, shorter 8/8 third floor just below main cornice; carved central doorway, six-panel door between fluted composite half-columns supporting dentilled pediment with leaded fanlight; basically square plan, internal-wall chimneys (removed); shallow two-story rear ell part gable-capped. Photo 1: dark clapboard, white doorway surround, five-bay north facade.
Match: Top candidate d1907ab0 JPT Film & Events Center 25.9/14.1m area530 rejected as wrong/merged named theatre building. Reassigned e7691daf v3 (stored score 16.5/23.5m from NRHP point, area166m2): published coordinates 41.48972,-71.31417 fall inside this footprint, 14x12m square plan matches documented square plan, north facade on Touro St. Provisional reassignment flagged.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import json, sys
from pathlib import Path
REF="72000031"; NAME="Rogers, Joseph, House"; GERS="e7691daf-319c-42bc-bc22-a27add0aba58"
ANG=-6; EAVE=9.6; TOTAL=12.0
WALL=[0.34, 0.22, 0.18]; ROOF=[0.42, 0.38, 0.34]; ACCENT=[0.13, 0.17, 0.21]; TRIM=[0.92, 0.9, 0.85]; TEXTURE="shingle-wall"
ANCHOR=(-71.31415120, 41.48971035)
FOOTPRINTS=[
 {'gersId': 'e7691daf-319c-42bc-bc22-a27add0aba58', 'version': 3, 'outline': [[-71.3140542, 41.4897714], [-71.3142223, 41.4897876], [-71.3142491, 41.4896785], [-71.3141569, 41.4896695], [-71.3141541, 41.4896816], [-71.3140706, 41.4896735], [-71.3140542, 41.4897714]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000007000000f98ac97619d451c011c248d4b0be4440218bd9371cd451c040fe2d5cb1be444009d341a81cd451c0f486fbc8adbe444004d48a251bd451c0a12c7c7dadbe4440e059cc191bd451c0fab9fce2adbe4440a5e892bb19d451c0e31b0a9fadbe4440f98ac97619d451c011c248d4b0be4440",-71.31415120,41.48971035)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.2])
def build():
    s=UVSculptor(PTS,T,_th)
    s.gable_panel_step=1.2

    s.walls(-7,7,-4,7,0,9.6); s.roof_hip(-7,7,-4,7,9.6,12.0,4.0)
    s.walls(-2,5,-8,-4,0,6.2); s.roof_gable(-2,5,-8,-4,6.2,8.0,axis="v")
    # --- identity/openings ---
    for u in (-5.6,-2.8,2.8,5.6):
        s.win(((-7,7),(7,7)),(u+7)/14,1.15,1.25,3.55)
        s.win(((-7,7),(7,7)),(u+7)/14,1.15,4.45,6.75)
    for u in (-5.6,-2.8,0,2.8,5.6):
        s.win(((-7,7),(7,7)),(u+7)/14,1.1,7.65,9.25)
    s.win(((-7,7),(7,7)),0.5,1.25,0.25,3.1,"door",mat="trim")
    s.win(((-7,7),(7,7)),0.5,1.5,3.1,3.95,"arch",mat="trim")
    for u in (-1.05,1.05): s.column(u,7.22,0.2,3.55,r=0.14)
    s.box(-1.55,1.55,7.0,7.45,3.85,4.15,mat="trim")
    s.pyramid(0,7.22,1.65,0.32,4.15,4.75,mat="trim")
    s.steps(((-7,7),(7,7)),0.5,w=2.2,top=0.3,n=2)
    for v in (-1.5,1.8,5.0):
        for z0,z1 in ((1.25,3.55),(4.45,6.75),(7.65,9.25)):
            s.win(((7,-4),(7,7)),(v+4)/11,1.05,z0,z1)
            s.win(((-7,7),(-7,-4)),(7-v)/11,1.05,z0,z1)
    for u in (-4.5,0,4.5):
        s.win(((7,-4),(-7,-4)),(7-u)/14,1.05,4.45,6.75)
    for u in (0.5,3.5):
        s.win(((5,-8),(-2,-8)),(5-u)/7,0.95,1.2,3.2)
        s.win(((5,-8),(-2,-8)),(5-u)/7,0.95,3.9,5.7)
    # --- materials/refinement ---
    s.band(-7,7,-4,7,0,0.55,mat="trim",off=0.1)
    s.band(-7,7,-4,7,9.35,9.72,mat="trim",off=0.14)
    for u in (-6.85,6.85): s.box(u-0.16,u+0.16,6.85,7.18,0,9.6,mat="trim")
    s.chimney(-2.5,1.5,10.6,12.35,w=0.9,mat="accent")
    s.chimney(3.0,1.5,10.6,12.35,w=0.9,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.6m/total 12.0m from documented storeys/form in nomination Section 7 and photos.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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

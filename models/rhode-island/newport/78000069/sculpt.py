#!/usr/bin/env python3
"""Paradise School (78000069), Middletown, Newport County, RI.
Evidence: 1875 one-storey diminutive about 28 by 40 feet gable-roofed balloon-frame clapboard school on rubble-stone basement; ridge east-west, small inside chimney at western end, east gable-end entrance front, three symmetrically-spaced windows each longer side, western end no openings; sawn console brackets under overhang, window hoods on stick brackets, 6/6 side sash, paired 4/4 eastern windows, two doorways flanking joined window pair with peak-roofed hoods and transom tympana, wide stoop/steps, small oculus in east gable; belfry blown off 1954 (not modelled). Photo1 from southeast confirms white clapboard, dark roof, stone basement, twin doors.
Match: Chosen 3f55fa3f v2 score115.0 point-in-footprint name-sim 1.00 Paradise School area93.4m2; documented 28x40ft=104m2 plan inset in footprint. Confident.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 14 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import json, sys
from pathlib import Path
REF="78000069"; NAME="Paradise School"; GERS="3f55fa3f-e8ac-4f71-b314-674067d6dcb4"
ANG=14; EAVE=3.7; TOTAL=6.3
WALL=[0.93, 0.91, 0.85]; ROOF=[0.24, 0.22, 0.21]; ACCENT=[0.13, 0.17, 0.21]; TRIM=[0.96, 0.95, 0.92]; TEXTURE="stucco"
ANCHOR=(-71.26849050, 41.50161785)
FOOTPRINTS=[
 {'gersId': '3f55fa3f-e8ac-4f71-b314-674067d6dcb4', 'version': 2, 'outline': [[-71.2685734, 41.5016382], [-71.268551, 41.5015708], [-71.2684076, 41.5015975], [-71.26843, 41.5016649], [-71.2685734, 41.5016382]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000005000000d5647c4e30d151c050b637ae35c04440b89388f02fd151c07550d37833c04440ddff11972dd151c0b020cd5834c04440fad005f52dd151c08b86318e36c04440d5647c4e30d151c050b637ae35c04440",-71.26849050,41.50161785)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.1])
def build():
    s=UVSculptor(PTS,T,_th)
    def massing():
        s.walls(-6.1,6.1,-4.0,4.0,0,3.7); s.roof_gable(-6.1,6.1,-4.0,4.0,3.7,6.3,axis="u",over=0.45)
        s.band(-6.1,6.1,-4.0,4.0,0,0.75,mat="trim",off=0.12)
    def identity():
        for v,sgn in ((4.0,1),(-4.0,-1)):
            for u in (-3.8,0,3.8):
                s.win(((-6.1,v),(6.1,v)),(u+6.1)/12.2,1.05,1.15,3.15)
                s.box(u-0.75,u+0.75,v+sgn*0.02,v+sgn*0.42,3.22,3.38,mat="trim")
        # east entrance front: twin doors flanking paired windows, oculus
        s.win(((6.1,-4.0),(6.1,4.0)),0.5,1.7,1.15,3.15)
        for vv in (-2.35,2.35):
            s.win(((6.1,-4.0),(6.1,4.0)),(vv+4.0)/8.0,1.05,0.75,3.05,kind="door")
            s.roof_gable(6.05,6.85,vv-0.85,vv+0.85,3.25,3.85,axis="u",over=0.08)
        s.win(((6.1,-4.0),(6.1,4.0)),0.5,0.62,4.55,5.35,kind="disc")
        s.steps(((6.1,-4.0),(6.1,4.0)),0.5,w=5.6,top=0.75,n=4)
        s.chimney(-4.9,0,5.2,6.75,w=0.62,mat="accent")
    def refinement():
        s.brackets(((-6.1,4.25),(6.1,4.25)),3.68,n=13); s.brackets(((6.1,-4.25),(-6.1,-4.25)),3.68,n=13)
        s.band(-6.1,6.1,-4.0,4.0,3.45,3.72,mat="trim",off=0.14)
        for u in (-6.05,6.05):
            for v in (-3.95,3.95): s.box(u-0.14,u+0.14,v-0.14,v+0.14,0.75,3.7,mat="trim")
    massing(); identity(); refinement()
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.7m/ridge 6.3m from one-storey 28x40ft text+photo; Overture h3.92 is eave-scale only.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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

#!/usr/bin/env python3
"""Murphy, Dennis J., House at Ogden Farm (07001269), Middletown, Newport County, RI.
Evidence: c.1900 vernacular Queen Anne 2x4-bay 2.25-story wood frame, ell west, cross-gable asphalt roof central brick chimney + ell-end chimney, east facade end gable + full-width hip-roof porch turned posts spool screens/brackets, decorative bargeboards peak grillwork, clapboard 1st + decorative shingle bands flared at 2nd, 2-story flat-roof tripartite bay south, oriel north stair landing stained glass, 2/1 sash, rubble foundation. Garage north not modelled. Photos PDF not digitized; text only.
Match: Top candidate 2f9a8ee4 score90.0 point-in-footprint dist0 area156.9m2. Confident; footprint east block + west ell matches plan.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials candidate."""
import json, sys
from pathlib import Path
REF="07001269"; NAME="Murphy, Dennis J., House at Ogden Farm"; GERS="2f9a8ee4-3495-47d0-9e23-fa9967a2af6d"
ANG=0; EAVE=6.6; TOTAL=10.2
WALL=[0.72, 0.64, 0.52]; ROOF=[0.3, 0.29, 0.28]; ACCENT=[0.15, 0.19, 0.21]; TRIM=[0.93, 0.9, 0.83]; TEXTURE="shingle"
ANCHOR=(-71.2617411, 41.5224257)
FOOTPRINTS=[
 {'gersId': '2f9a8ee4-3495-47d0-9e23-fa9967a2af6d', 'version': 4, 'outline': [[-71.2616476, 41.522367], [-71.2616432, 41.5224401], [-71.2617304, 41.522443], [-71.2617292, 41.5224631], [-71.2618455, 41.522467], [-71.261851, 41.5223738], [-71.2616476, 41.522367]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000007000000ec4493d5bed051c03cc1feebdcc2444021ce1ec3bed051c03acf3351dfc244409e17dd30c0d051c017838769dfc24440219ad42bc0d051c0f3ee2312e0c24440b5c6a013c2d051c09f1edb32e0c24440315bb22ac2d051c0c4a40925ddc24440ec4493d5bed051c03cc1feebdcc24440",-71.2617411,41.5224257)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])  # ~0.9m wall/opening panels, openings proud
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)

    # u east, v north; east facade = +u
    s.walls(-1.0,8.0,-6.2,2.0,0,6.6)                 # east main block
    s.roof_gable(-1.0,8.0,-6.2,2.0,6.6,9.8,axis="u") # main ridge E-W
    s.walls(2.5,8.0,-6.2,2.0,6.6,7.4)                # cross-gable east arm walls
    s.roof_gable(2.5,8.0,-6.2,2.0,7.4,10.2,axis="v") # east end gable
    s.walls(-9.0,-1.0,-5.5,4.4,0,6.2)                # west kitchen ell
    s.roof_gable(-9.0,-1.0,-5.5,4.4,6.2,9.2,axis="u")
    s.walls(1.2,4.6,-7.3,-6.2,0,6.4)                 # south 2-story bay
    s.box(1.0,4.8,-7.5,-6.0,6.4,6.7,mat="roof")
    s.chimney(2.8,-2.0,9.4,11.0,w=0.85,mat="accent")
    s.chimney(-8.4,-0.5,8.6,10.0,w=0.75,mat="accent")

    # east porch full width hip roof, turned posts, entry + tall window
    s.box(8.0,10.3,-6.2,2.0,0.35,0.65,mat="trim")
    s.roof_hip(8.0,10.3,-6.2,2.0,3.55,4.55,1.0)
    for v in (-5.8,-3.4,-1.0,1.6): s.column(10.05,v,0.65,3.55,r=0.11)
    s.rail(((10.1,-6.0),(10.1,1.8)),0.65,1.55,n=14)
    s.win(((8.0,-6.2),(8.0,2.0)),0.78,1.15,0.65,2.95,"door")
    s.win(((8.0,-6.2),(8.0,2.0)),0.30,1.25,0.8,3.1)
    for v in (-4.6,-2.1,0.4): s.win(((8.0,-6.2),(8.0,2.0)),(v+6.2)/8.2,1.05,4.35,6.25)
    s.win(((8.0,-6.2),(8.0,2.0)),0.5,1.0,7.7,9.3)    # gable window
    s.steps(((8.0,-6.2),(8.0,2.0)),0.78,w=1.9,top=0.65,n=3)
    # south tripartite bay + windows; north oriel + windows
    for u in (1.9,2.9,3.9):
        s.win(((1.2,-7.3),(4.6,-7.3)),(u-1.2)/3.4,0.85,1.05,3.2); s.win(((1.2,-7.3),(4.6,-7.3)),(u-1.2)/3.4,0.85,4.2,6.15)
    for u in (-7.5,-4.5,6.3):
        s.win(((-9.0,-5.5),(8.0,-6.2)),(u+9.0)/17.0,1.0,1.1,3.25); s.win(((-9.0,-5.5),(8.0,-6.2)),(u+9.0)/17.0,1.0,4.3,6.2)
    s.box(3.4,5.2,2.0,3.0,3.4,6.1,mat="wall")         # north oriel
    s.roof_hip(3.4,5.2,2.0,3.0,6.1,6.85,0.55)
    s.win(((3.4,3.0),(5.2,3.0)),0.5,1.15,3.9,5.9,"arch")
    for u in (-7.0,-3.5):
        s.win(((-1.0,4.4),(-9.0,4.4)),(-1.0-u)/8.0,1.0,1.1,3.25); s.win(((-1.0,4.4),(-9.0,4.4)),(-1.0-u)/8.0,1.0,4.3,6.0)
    for u in (0.5,6.8):
        s.win(((8.0,2.0),(-1.0,2.0)),(8.0-u)/9.0,1.0,1.1,3.25); s.win(((8.0,2.0),(-1.0,2.0)),(8.0-u)/9.0,1.0,4.3,6.2)
    for v in (-3.5,0.5,3.2):
        s.win(((-9.0,4.4),(-9.0,-5.5)),(4.4-v)/9.9,0.95,1.1,3.2); s.win(((-9.0,4.4),(-9.0,-5.5)),(4.4-v)/9.9,0.95,4.2,6.0)
    s.win(((-9.0,4.4),(-9.0,-5.5)),0.5,1.0,0.4,2.7,"door")

    s.band(-1.0,8.0,-6.2,2.0,0,0.7,mat="accent",off=0.11)
    s.band(-9.0,-1.0,-5.5,4.4,0,0.65,mat="accent",off=0.11)
    s.band(-1.0,8.0,-6.2,2.0,3.55,3.95,mat="trim",off=0.17)  # flared shingle band
    s.band(-9.0,-1.0,-5.5,4.4,3.45,3.8,mat="trim",off=0.15)
    s.band(-1.0,8.0,-6.2,2.0,6.35,6.62,mat="trim",off=0.10)
    s.brackets(((8.0,-6.2),(8.0,2.0)),3.55,n=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m cross-gable ridge 10.2m 2.25-story; Overture h6.18 near eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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

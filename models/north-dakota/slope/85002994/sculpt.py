#!/usr/bin/env python3
"""Original Slope County Courthouse (85002994), Amidon, Slope County, ND.
Evidence: Original Slope County Courthouse: diminutive wood-frame, lap siding/cornerboards, gable roof, gabled vestibule with projecting gabled tower signed 'Prairie Senior Citizens Center', rear shed-roofed 22x18ft addition; moved to site c.1915.
Evidence: 2014 removal: siding replaced larger lap, bright red metal roof, entry framed to single six-panel steel door, concrete slab steps, windows replaced/framed smaller; interior remodelled; integrity lost, REMOVAL requested 2015, census STATUS=Removed.
Evidence: 2014 photos: white siding, red standing-seam roofs on main/vestibule/tower, sign on tower, ramp.
Match: Chosen 5b726d32 score90 point-in-footprint but ML polygon 15.3x37.1m/525.5m2 merges far beyond the building; model built to photo proportions in southern part of footprint, anchor (ring vertex-mean) offset north. Flagged merged.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="85002994"; NAME="Original Slope County Courthouse"; GERS="5b726d32-a2de-4baa-bec5-da1b89e2557f"
ANG=0; EAVE=3.6; TOTAL=8.4
WALL=[0.93, 0.93, 0.9]; ROOF=[0.75, 0.08, 0.06]; ACCENT=[0.2, 0.2, 0.22]; TEXTURE="clapboard"
ANCHOR=(-103.322468, 46.481660833333336)
FOOTPRINTS=[
 {'gersId': '5b726d32-a2de-4baa-bec5-da1b89e2557f', 'version': 4, 'outline': [[-103.322369, 46.481586], [-103.322371, 46.481867], [-103.32257, 46.481866], [-103.322567, 46.48153], [-103.322465, 46.48153], [-103.322466, 46.481586], [-103.322369, 46.481586]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a10f96b1a1d459c0111b2c9ca43d4740728bf9b9a1d459c0c5025fd1ad3d4740ed2aa4fca4d459c0f486fbc8ad3d474035f10ef0a4d459c07d0569c6a23d4740b2463d44a3d459c07d0569c6a23d47409b046f48a3d459c0111b2c9ca43d4740a10f96b1a1d459c0111b2c9ca43d4740",-103.322468,46.481660833333336)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing / stage-2 identity / stage-3 materials (folded final)

    s.walls(-3.8,3.8,-6.0,6.0,0,3.6); s.roof_gable(-3.8,3.8,-6.0,6.0,3.6,5.6,axis="v",over=0.45)
    s.walls(-2.6,2.6,-9.5,-6.0,0,3.1); s.roof_gable(-2.6,2.6,-9.5,-6.0,3.1,4.7,axis="v",over=0.4)
    s.walls(-1.8,1.8,-7.6,-4.6,3.1,7.0); s.roof_gable(-1.8,1.8,-7.6,-4.6,7.0,8.4,axis="v",over=0.55)
    s.walls(-3.4,3.4,6.0,9.4,0,2.9); s.roof_shed_v(-3.4,3.4,6.0,9.4,3.35,2.9,over=0.35)

    s.win(((-2.6,-9.5),(2.6,-9.5)),0.5,1.1,0.1,2.45,"door")
    s.win(((-2.6,-9.5),(-2.6,-6.0)),0.5,0.8,1.5,2.3)
    s.win(((-3.4,9.4),(3.4,9.4)),0.5,0.95,1.3,2.5)

    s.box(-1.35,1.35,-7.72,-7.55,5.55,6.45,mat="trim")
    s.band(-1.8,1.8,-7.6,-4.6,6.65,7.0,mat="roof",off=0.16)
    s.band(-2.6,2.6,-9.5,-6.0,2.78,3.1,mat="roof",off=0.14)
    s.steps(((-2.6,-9.5),(2.6,-9.5)),0.5,w=2.2,top=0.35,n=2)
    s.rail(((-2.4,-10.6),(-0.7,-9.6)),0.35,1.25,n=5); s.rail(((0.7,-9.6),(2.4,-10.6)),0.35,1.25,n=5)
    s.column(2.6,2.0,5.2,6.6,r=0.09,mat="accent")
    # stage-5 fix round (judge largest discrepancy; regression-checked vs stage-3)
    for v in (-4.6,-2.3,0,2.3,4.6):                         # regular side sash (2014 photos)
        s.win(((-3.8,-6.0),(-3.8,6.0)),(v+6.0)/12.0,0.85,1.45,2.75)
        s.win(((3.8,6.0),(3.8,-6.0)),(6.0-v)/12.0,0.85,1.45,2.75)
    s.win(((-2.6,-9.5),(-2.6,-6.0)),0.5,0.8,1.5,2.3)
    s.win(((2.6,-6.0),(2.6,-9.5)),0.5,0.8,1.5,2.3)
    s.win(((-1.8,-7.6),(1.8,-7.6)),0.5,0.9,4.6,5.5)         # tower window under sign
    s.box(-1.55,1.55,-7.78,-7.58,5.6,6.55,mat="trim")        # tower sign board
    s.box(-1.35,1.35,-7.86,-7.76,5.85,6.3,mat="roof")        # red sign lettering band
    for u,v in ((-3.8,-6.0),(-3.8,6.0),(3.8,-6.0),(3.8,6.0),(-2.6,-9.5),(2.6,-9.5)):
        s.box(u-0.13,u+0.13,v-0.13,v+0.13,0,3.6,mat="trim")  # cornerboards
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/main ridge 5.6m/tower 8.4m from 2014 photos.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

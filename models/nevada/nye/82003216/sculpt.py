#!/usr/bin/env python3
"""Bass Building (119 St. Patrick, Tonopah).
Evidence: Two-story, 30 ft wide x 100 ft long, low hipped corrugated-steel roof; front 60 ft (1904) stone, coursed dressed front facade 24 ft high, pair of windows separated by doorway at both levels (upper door filled ca.1917), random stone sides with four evenly placed segmental-arch windows per level, 1913 rear extension wood frame clad in pressed-ashlar steel siding matching massing (rear photo 1980 viewed).
MATCH: REASSIGNED by name+exact size: chosen named Bass Building c920be91 sides 31.7x9.3 m vs documented 30.5x9.1 m, 67.0 m from point; top 2c1f86d7 assigned to Brokers Exchange instead (duplicate-GERS avoided).
Frame u at -160.85 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -15.39..15.39 m, V -4.51..4.51 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003216"; NAME='Bass Building'; GERS="c920be91-2df5-4f30-aade-c06d795f6226"
ANG=-160.85; EAVE=7.3; TOTAL=8.8
U0,U1,V0,V1=-15.39,15.39,-4.51,4.51
WALL=[0.58, 0.52, 0.44, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.38, 0.34, 0.3, 1]; TEXTURE="stone"
ANCHOR=(-117.231629, 38.06754085)
FOOTPRINTS=[
 {'gersId': 'c920be91-2df5-4f30-aade-c06d795f6226', 'version': 1, 'outline': [[-117.2314758, 38.0676276], [-117.2318175, 38.0675335], [-117.2317822, 38.0674541], [-117.2314405, 38.0675482], [-117.2314758, 38.0676276]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000030b4df7fd04e5dc04b276d05a8084340fe481119d64e5dc035f10ef0a4084340e0320285d54e5dc095bd0056a2084340139ed0ebcf4e5dc0abf35e6ba508434030b4df7fd04e5dc04b276d05a8084340",-117.231629,38.06754085)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.45,mat='accent')
    s.walls(U0,U1,V0,V1,0.45,7.3)
    s.roof_hip(U0,U1,V0,V1,7.3,8.8,3.83,over=0.45)
    # stage 2: openings / identity features
    W(((U0,V0),(U1,V0)),[0.2, 0.4, 0.6, 0.8],1.0,1.1,3.1); W(((U1,V1),(U0,V1)),[0.2, 0.4, 0.6, 0.8],1.0,1.1,3.1)
    W(((U1,V0),(U1,V1)),[0.333, 0.667],1.0,1.1,3.1); W(((U0,V1),(U0,V0)),[0.333, 0.667],1.0,1.1,3.1)
    W(((U0,V0),(U1,V0)),[0.2, 0.4, 0.6, 0.8],1.0,4.3,6.3); W(((U1,V1),(U0,V1)),[0.2, 0.4, 0.6, 0.8],1.0,4.3,6.3)
    W(((U1,V0),(U1,V1)),[0.333, 0.667],1.0,4.3,6.3); W(((U0,V1),(U0,V0)),[0.333, 0.667],1.0,4.3,6.3)
    W(((U1,V0),(U1,V1)),[0.30,0.70],1.1,1.0,3.2,'arch'); W(((U1,V0),(U1,V1)),[0.30,0.70],1.1,4.2,6.4,'arch')
    W(((U1,V0),(U1,V1)),[0.5],1.2,0.05,2.8,'door')
    # stage 3: materials / refinement
    s.band(U0,U1,V0,V1,3.65,3.9,mat='trim',off=0.07); s.band(U0,U1,V0,V1,6.9,7.3,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Front facade documented 24 ft = 7.3 m eave; low hip ridge inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

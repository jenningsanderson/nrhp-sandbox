#!/usr/bin/env python3
"""Carson Brewing Company (102 S. Division St., Carson City).
Evidence: Carson Brewing Company 1864 building, 102 S Division (SW corner King/Division). NPS Text Section 7 + Photos viewed. Nomination is ONLY the two-story 1864 portion of the block-size complex; rectangular, axis N-S, facing N (King), coursed sandstone plinth, soft painted brick common bond, low segmental arches brick voussoirs, no W windows (one bricked), French doors N entries (12 lights), E doors panelled/sidelights/transom, iron hinge rings. Rest of complex NOT modelled.
MATCH: Top score 90, point-in-footprint, but footprint 1156 m2 / 51x51 m is the whole Brewery Arts complex (merged flag). Model is the 1864 portion only, offset to NW quadrant of footprint; anchor = complex vertex-mean, placement provisional.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78003210"; NAME="Carson Brewing Company"; GERS="0fd5e41b-01e0-4bb1-8cbe-86f562dea350"
ANG=0; EAVE=8.0; TOTAL=8.9
WALL=[0.72, 0.48, 0.38, 1]; ROOF=[0.4, 0.36, 0.33, 1]; ACCENT=[0.3, 0.24, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-119.76992745714286,39.16355980714286)
FOOTPRINTS=[
 {'gersId': '0fd5e41b-01e0-4bb1-8cbe-86f562dea350', 'version': 2, 'outline': [[-119.7696533, 39.163801], [-119.7698014, 39.1638023], [-119.7698036, 39.1636485], [-119.7699186, 39.1636495], [-119.7699193, 39.1636028], [-119.7699748, 39.1636032], [-119.7699759, 39.1635237], [-119.7699835, 39.1635238], [-119.7699839, 39.1634978], [-119.7702447, 39.1635], [-119.7702469, 39.1633424], [-119.7699116, 39.1633396], [-119.7699093, 39.1635024], [-119.7696576, 39.1635003], [-119.7696533, 39.163801]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000008b30eaff41f15dc0ab06616ef7944340905a176d44f15dc03ac14879f7944340f595517644f15dc00dc51d6ff294434041e5a95846f15dc0dd408177f2944340ca83995b46f15dc05bc4c1eff0944340a02f624447f15dc0aec21cf3f0944340534dff4847f15dc07acf3758ee9443406abddf6847f15dc00f8f0e59ee944340943c8d6a47f15dc0e6fbf37eed944340b61a6db04bf15dc0b0726891ed9443401b56a7b94bf15dc06b065d67e8944340e8b34d3b46f15dc02412e04fe8944340b818a83146f15dc0a4688aa5ed9443408b47f31142f15dc06fb1ec93ed9443408b30eaff41f15dc0ab06616ef7944340",-119.76992745714286,39.16355980714286)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Round 1: footprint lock + massing
    s.box(-20.5,-3.5,1.5,24.5,0,0.8,mat='trim')  # sandstone plinth, NW portion of complex footprint
    s.walls(-20,-4,2,24,0.8,8.0)  # 1864 two-story block, axis N-S
    s.box(-20.3,-3.7,1.7,24.3,8.0,8.3,mat='roof')  # flat roof (photo p.1 E side)
    s.walls(-20,-4,2,24,8.0,8.9,sides='NESW')  # parapet
    # Round 2: openings / identity features
    W((-19,24),(-5,24),[0.22,0.78],1.7,0.9,3.9,'door'); W((-19,24),(-5,24),[0.5],1.7,0.9,3.9,'door')
    W((-19,24),(-5,24),[0.12,0.31,0.5,0.69,0.88],1.15,5.0,7.4,'arch')  # five segmental upper (stage 5)
    W((-19,24),(-5,24),[0.22,0.5,0.78],1.7,3.95,4.55,'arch')  # French-door transom arches
    W((-4,4),(-4,22),[0.12,0.28,0.60,0.76,0.90],1.15,1.5,4.1,'arch')
    W((-4,4),(-4,22),[0.12,0.28,0.44,0.60,0.76,0.90],1.15,5.0,7.4,'arch')  # full E bay rhythm
    W((-4,4),(-4,22),[0.44],1.5,0.9,3.8,'door'); W((-4,4),(-4,22),[0.44],1.5,3.85,4.4,'arch')
    W((-5,2),(-19,2),[0.22,0.5,0.78],1.15,5.0,7.4,'arch'); W((-5,2),(-19,2),[0.35,0.65],1.15,1.5,4.1,'arch')
    # W wall intentionally blank (nomination: no W windows)
    s.steps(((-19,24),(-5,24)),0.5,w=3.0,top=0.8,n=3)
    # Round 3: materials / refinement (candidate, pending judge)
    s.band(-20,-4,2,24,7.5,8.0,mat='trim',off=0.14)
    s.band(-20,-4,2,24,4.45,4.75,mat='trim',off=0.1)
    s.chimney(-12,18,9.0,10.6,0.9,mat='accent')
    # Stage 5: segmental voussoir bands over N/E arches; merged-complex flag kept
    s.seg((-19.5,24),(-4.5,24),7.45,7.68,mat='trim',off=0.09); s.seg((-4,3.5),(-4,22.5),7.45,7.68,mat='trim',off=0.09)
    s.seg((-19.5,24),(-4.5,24),4.55,4.72,mat='trim',off=0.08); s.seg((-4,3.5),(-4,22.5),4.15,4.32,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0 m two tall stories / parapet 8.9 m flat roof photo photo proportion; Overture 6.59 m ML mean.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

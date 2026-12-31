#!/usr/bin/env python3
"""Greene-Bowen House (74000038), Warwick, Kent County, RI.
Evidence: Fones Greene House c.1715: two-storey core 27x27ft facing south, one-storey mid-18th-c. additions; brick chimney stack nearly fills west side (6x21ft, Flemish bond painted bone white like clapboard exterior).
Evidence: West one-storey lean-to 10x27ft; second 6ft lean-to across back; lowered gable pitch creating classic saltbox profile; 6/6 sash south elevation; heavy oak post-and-beam, brick nogging.
Evidence: Photos from SW and NW: white clapboard, dark roof, west lean-to shed roof, south door + two windows/floor east of chimney, long north lean-to, late-19th-c. cottage separate in background (not modelled as historic core).
Match: Chosen nearest 38821ac3 score 63.5 dist 6.5m polygon-overlap 1.00 area 170.1m2 (>=34). Outline larger than 27ft core+lean-tos (merged later mass east/north, modelled low subordinate, unverified). Rejected 17769434 (40.5, 29.5m, 125.8m2) farther north as cottage/barn on property. Identity: strong for west/south core, footprint merged.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 32 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="74000038"; NAME="Greene-Bowen House"; GERS="38821ac3-cde9-45c0-bd2c-7b4eb38fbb48"
ANG=32; EAVE=5.9; TOTAL=8.6
WALL=[0.92, 0.9, 0.84]; ROOF=[0.3, 0.29, 0.27]; ACCENT=[0.16, 0.15, 0.14]; TEXTURE="clapboard"
ANCHOR=(-71.4213259, 41.6908352875)
FOOTPRINTS=[
 {'gersId': '38821ac3-cde9-45c0-bd2c-7b4eb38fbb48', 'version': 4, 'outline': [[-71.4212373, 41.6908116], [-71.4212715, 41.6908514], [-71.4212346, 41.690869], [-71.4212785, 41.6909201], [-71.4213906, 41.6908664], [-71.4213613, 41.6908323], [-71.4214411, 41.6907941], [-71.4213923, 41.6907374], [-71.4212373, 41.6908116]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000bed64a8df5da51c046d9b6836cd8444029cfbc1cf6da51c0aab294d16dd8444065bcf781f5da51c0fd6838656ed844408200193af6da51c014d3e01170d84440e0754710f8da51c0dff3684f6ed8444034d36295f7da51c09ec25b316dd844402d6c17e4f8da51c087e2e9f06bd8444051d26817f8da51c0e28f47156ad84440bed64a8df5da51c046d9b6836cd84440",-71.4213259,41.6908352875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(-7.2,1.0,-6.3,1.9,0,5.9)
    # saltbox: steep south slope, long north slope over back lean-to
    s.B.roof_quad("roof",(s.T(-7.5,-6.6),5.9),(s.T(1.3,-6.6),5.9),(s.T(1.3,-2.2),8.6),(s.T(-7.5,-2.2),8.6))
    s.B.roof_quad("roof",(s.T(1.3,4.2),3.6),(s.T(-7.5,4.2),3.6),(s.T(-7.5,-2.2),8.6),(s.T(1.3,-2.2),8.6))
    # stage-5: saltbox gable ends closed over back lean-to profile
    _P=__import__('sculpt_lib').P
    for u in (-7.2,1.0):
        s.B.g.triangle("wall",_P(s.T(u,-6.3),5.9),_P(s.T(u,1.9),5.9),_P(s.T(u,-2.2),8.6))
        s.B.g.triangle("wall",_P(s.T(u,1.9),5.9),_P(s.T(u,4.0),3.6),_P(s.T(u,-2.2),8.6))
    s.walls(-10.4,-7.2,-6.3,1.2,0,2.9); s.roof_shed_u(-10.4,-7.2,-6.3,1.2,2.9,4.4)
    s.walls(-7.2,1.0,1.9,4.0,0,3.4)
    s.walls(1.0,8.4,-5.2,4.6,0,2.7,mat="trim"); s.roof_shed_v(1.0,8.4,-5.2,4.6,2.7,3.3)  # stage-5: merged east mass subordinated, unverified
    # stage-2 identity/openings
    for u in (-2.6,0.0):
        s.win(((-7.2,-6.3),(1.0,-6.3)),(u+7.2)/8.2,0.9,1.0,2.9); s.win(((-7.2,-6.3),(1.0,-6.3)),(u+7.2)/8.2,0.9,3.8,5.6)
    s.win(((-7.2,-6.3),(1.0,-6.3)),(-4.6+7.2)/8.2,1.05,0.1,2.7,"door")
    s.win(((-10.4,-6.3),(-7.2,-6.3)),0.35,0.8,1.1,2.3); s.win(((-10.4,-6.3),(-7.2,-6.3)),0.78,1.0,0.1,2.5,"door")
    for v in (-3.5,0.5):
        s.win(((1.0,-6.3),(1.0,1.9)),(v+6.3)/8.2,0.9,1.0,2.9); s.win(((1.0,-6.3),(1.0,1.9)),(v+6.3)/8.2,0.9,3.8,5.6)
    s.win(((1.0,-6.3),(1.0,1.9)),0.5,0.75,6.6,7.9)
    for u in (-5.5,-2.0,0.2): s.win(((1.0,4.0),(-7.2,4.0)),(1.0-u)/8.2,0.85,1.0,2.6)
    s.box(-7.6,-6.2,-5.6,0.8,0,8.55,mat="wall")  # west stone-ender stack 6x21ft, painted white
    s.box(-7.72,-6.08,-5.72,0.92,8.55,8.8,mat="trim")  # stage-5: stack cap at ridge height
    s.box(-7.15,-6.65,-2.7,-2.1,8.8,9.15,mat="accent")  # flue
    for v in (-3.0,0.5,3.5): s.win(((8.4,-5.2),(8.4,4.6)),(v+5.2)/9.8,0.9,0.8,2.2)
    # stage-3 materials/refinement
    s.band(-7.2,1.0,-6.3,1.9,0,0.4,mat="accent",off=0.06)
    s.band(-7.2,1.0,-6.3,1.9,5.65,5.92,mat="trim",off=0.08)
    # stage-5: readable south front — trim frames, door surround, steps;
    # lean-to pitches checked vs SW/NW photos (west shed rises to core, back slope long)
    for u in (-2.6,0.0):
        for _h0,_h1 in ((1.0,2.9),(3.8,5.6)):
            s.box(u-0.62,u+0.62,-6.48,-6.28,_h1,_h1+0.16,mat="trim")
            s.box(u-0.58,u+0.58,-6.46,-6.30,_h0-0.12,_h0,mat="trim")
    for _u0,_u1 in ((-5.28,-5.08),(-4.12,-3.92)): s.box(_u0,_u1,-6.52,-6.28,0,2.9,mat="trim")
    s.box(-5.35,-3.85,-6.55,-6.26,2.7,2.92,mat="trim")
    s.steps(((-7.2,-6.3),(1.0,-6.3)),(-4.6+7.2)/8.2,w=1.7,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Core eave 5.9m ridge 8.6m (2 storeys + saltbox roof, photos); lean-tos 2.9-3.4m; Overture height 5.15m close to eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    import json as _j
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL+[1]
    _p.write_text(_j.dumps(_d,separators=(",",":")))
if __name__=="__main__":
    main()

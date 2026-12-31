#!/usr/bin/env python3
"""Paine House (74000039), Coventry, Kent County, RI.
Evidence: 2.5-storey shingled house on stone foundation, broad gable roof of steeper pitch on south; south entrance four-panel door, four-light transom, moulded frame; 6/6 sash plain wood-pegged frames; present chimney centrally located.
Evidence: Photo south+west: dark wood shingles, white trim, many irregular bays, small windows under low south eave, exposed basement with tavern entrance at ground level west, brick chimney near ridge.
Evidence: Original one-room SE corner, later enlarged; tavern use.
Match: Chosen named 6ab68396 score 33.7 dist 25.2m area 175.7m2 name-sim 0.76 'Paine House Museum'. Rejected nearer unnamed c2a39c05 (29.0, 11.0m, 180.2m2) as neighbour: explicit reassignment by name convergence, score just under 34 but name+form (18.6x10.8m shingled saltbox-like plan) converge. Identity: strong by name, flagged reassigned.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="74000039"; NAME="Paine House"; GERS="6ab68396-afe4-4517-8c17-0787649cae81"
ANG=-6; EAVE=5.4; TOTAL=9.6
WALL=[0.36, 0.29, 0.23]; ROOF=[0.27, 0.25, 0.23]; ACCENT=[0.13, 0.12, 0.11]; TEXTURE="shingle"  # stage-5: nomination shingled, not clapboard
ANCHOR=(-71.56441115, 41.69133563333333)
FOOTPRINTS=[
 {'gersId': '6ab68396-afe4-4517-8c17-0787649cae81', 'version': 2, 'outline': [[-71.5643057, 41.6912692], [-71.5642912, 41.6913656], [-71.5643805, 41.6913731], [-71.5644481, 41.6913563], [-71.5645151, 41.6913619], [-71.5645263, 41.6912877], [-71.5643057, 41.6912692]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000929ca7951de451c0b55d57827bd84440eb5ad6581de451c02aca00ab7ed84440028063cf1ee451c0c5eaeae97ed844408572ecea1fe451c01931fd5c7ed844404826f10321e451c0a719f78b7ed84440d70eeb3221e451c043d0871d7cd84440929ca7951de451c0b55d57827bd84440",-71.56441115,41.69133563333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(-9.0,9.6,-6.4,4.4,0,5.4); s.walls(-9.0,9.6,2.0,4.4,5.4,6.8)
    s.B.roof_quad("roof",(s.T(-9.3,-6.7),5.4),(s.T(9.9,-6.7),5.4),(s.T(9.9,1.2),9.6),(s.T(-9.3,1.2),9.6))
    s.B.roof_quad("roof",(s.T(9.9,4.7),6.8),(s.T(-9.3,4.7),6.8),(s.T(-9.3,1.2),9.6),(s.T(9.9,1.2),9.6))
    for u in (-9.0,9.6):
        s.B.g.triangle("wall",__import__('sculpt_lib').P(s.T(u,-6.4),5.4),__import__('sculpt_lib').P(s.T(u,4.4),6.8),__import__('sculpt_lib').P(s.T(u,1.2),9.6))
    # stage-2 identity/openings
    for u in (-7.5,-5.0,-2.5,2.5,5.0,7.5):
        s.win(((-9.0,-6.4),(9.6,-6.4)),(u+9.0)/18.6,0.95,1.1,3.1); s.win(((-9.0,-6.4),(9.6,-6.4)),(u+9.0)/18.6,0.9,3.8,5.2)
    s.win(((-9.0,-6.4),(9.6,-6.4)),0.5,1.15,0.15,3.0,"door")
    # stage-5: moulded entrance frame + four-light transom
    s.win(((-9.0,-6.4),(9.6,-6.4)),0.5,1.3,3.05,3.45)
    for _u0,_u1 in ((-0.72,-0.52),(0.72,0.92)): s.box(_u0,_u1,-6.72,-6.36,0,3.5,mat="trim")
    s.box(-0.85,1.05,-6.78,-6.34,3.45,3.72,mat="trim")
    for v in (-4.0,-0.5,2.8):
        s.win(((-9.0,4.4),(-9.0,-6.4)),(4.4-v)/10.8,0.9,1.1,3.1); s.win(((-9.0,4.4),(-9.0,-6.4)),(4.4-v)/10.8,0.9,3.8,5.6)
        s.win(((9.6,-6.4),(9.6,4.4)),(v+6.4)/10.8,0.9,1.1,3.1); s.win(((9.6,-6.4),(9.6,4.4)),(v+6.4)/10.8,0.9,3.8,5.6)
    for u in (-6.0,-2.0,2.0,6.0):
        s.win(((9.6,4.4),(-9.0,4.4)),(9.6-u)/18.6,0.9,1.1,3.1); s.win(((9.6,4.4),(-9.0,4.4)),(9.6-u)/18.6,0.9,4.2,6.2)
    s.chimney(0.3,1.2,8.0,10.3,w=0.95,mat="wall")  # stage-5: smaller cap
    # stage-5: exposed-basement tavern entrance, west end at ground level
    s.seg((-9.0,-6.4),(-9.0,4.4),0,1.05,mat="accent",off=0.04)  # stone basement face
    s.win(((-9.0,4.4),(-9.0,-6.4)),(4.4+5.0)/10.8,1.1,0.05,1.95,"door")
    for _v0,_v1 in ((-5.78,-5.58),(-4.42,-4.22)): s.box(-9.24,-8.96,_v0,_v1,0,2.05,mat="trim")
    s.box(-9.28,-8.94,-5.85,-4.15,1.95,2.18,mat="trim")
    # stage-3 materials/refinement
    s.band(-9.0,9.6,-6.4,4.4,0,0.7,mat="accent",off=0.07)
    s.band(-9.0,9.6,-6.4,4.4,5.15,5.42,mat="trim",off=0.08)
    # stage-5: white trim frames on south + west windows
    for u in (-7.5,-5.0,-2.5,2.5,5.0,7.5):
        for _h0,_h1 in ((1.1,3.1),(3.8,5.2)):
            s.box(u-0.65,u+0.65,-6.58,-6.38,_h1,_h1+0.16,mat="trim")
            s.box(u-0.60,u+0.60,-6.56,-6.40,_h0-0.12,_h0,mat="trim")
            s.box(u-0.58,u-0.45,-6.54,-6.40,_h0,_h1,mat="trim"); s.box(u+0.45,u+0.58,-6.54,-6.40,_h0,_h1,mat="trim")
    for v in (-4.0,-0.5,2.8):
        for _h0,_h1 in ((1.1,3.1),(3.8,5.6)):
            s.box(-9.18,-8.98,v-0.62,v+0.62,_h1,_h1+0.16,mat="trim")
            s.box(-9.16,-9.0,v-0.58,v+0.58,_h0-0.12,_h0,mat="trim")
    # stage-5: small windows under the low south eave, between bays
    for u in (-6.25,-3.75,3.75,6.25):
        s.win(((-9.0,-6.4),(9.6,-6.4)),(u+9.0)/18.6,0.55,4.5,5.25)
        s.box(u-0.42,u+0.42,-6.56,-6.40,5.25,5.38,mat="trim")
    # stage-5: shingle course bands, south + west
    for _h in (0.95,1.85,2.75,3.65,4.55):
        s.seg((9.6,-6.4),(-9.0,-6.4),_h,_h+0.08,mat="roof",off=0.03)
        s.seg((-9.0,-6.4),(-9.0,4.4),_h,_h+0.08,mat="roof",off=0.03)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'South eave 5.4m north eave 6.8m ridge 9.6m from 2.5 storeys + steep south pitch/photo; Overture height 4.84m not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    import json as _j
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL+[1]
    _p.write_text(_j.dumps(_d,separators=(",",":")))
if __name__=="__main__":
    main()

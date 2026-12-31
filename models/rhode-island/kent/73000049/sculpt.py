#!/usr/bin/env python3
"""Clapp, Silas, House (73000049), West Warwick, Kent County, RI.
Evidence: 1804 main block 31 x 35.5 ft, 2.5 storeys, cut fieldstone foundation, timber frame clapboarded cedar front / shingled elsewhere, wood-shingled gable roof, one central brick chimney (9ft sq 1st floor, 6ft 2nd).
Evidence: Entrance broken dentilled pediment on fluted pilasters, semicircular leaded fanlight, moulded keystone; 6/6 sash, splayed flat lintels, no main cornice moulding/returns; faces south; 12x12ft c.1900 ell at rear NE corner.
Evidence: Photo from south-west: dark walls, white-trim windows, five-bay south front with door right of centre, two windows/floor + garret pair on west gable end, low ell to east rear. Corn crib east not modelled.
Match: Chosen nearest c4adee0c score 30.1 dist 9.9m (<=25m assumptive, E. Greenwich Ave frontage, flagged) area 204.5m2. Rejected 8e36cd7a (26.9, 13.1m, 118m2 rect east) as neighbouring building: published coords 41.67361,-71.51361 fall at west end of chosen outline, whose west block = 31x35.5ft main house + rear ell, east strip merged later addition/carriage mass (modelled low, unverified). Identity: assumptive but convergent, footprint merged.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="73000049"; NAME="Clapp, Silas, House"; GERS="c4adee0c-2aa6-4897-bd89-1078036ae6fc"
ANG=6; EAVE=6.2; TOTAL=9.4
WALL=[0.3, 0.24, 0.2]; ROOF=[0.32, 0.28, 0.24]; ACCENT=[0.13, 0.12, 0.11]; TEXTURE="clapboard"
ANCHOR=(-71.513414725, 41.673730275)
FOOTPRINTS=[
 {'gersId': 'c4adee0c-2aa6-4897-bd89-1078036ae6fc', 'version': 4, 'outline': [[-71.5135392, 41.6737273], [-71.5135291, 41.6736539], [-71.513278, 41.6736731], [-71.5132889, 41.6737524], [-71.5133791, 41.6737455], [-71.513384, 41.6737812], [-71.5134626, 41.6737752], [-71.5134569, 41.6737336], [-71.5135392, 41.6737273]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b24d85d3dde051c011f637b23cd64440d68228a9dde051c053a97e4a3ad6444067f0f78bd9e051c0f4588eeb3ad6444097b9afb9d9e051c0feccc5843dd64440cb3c0334dbe051c0e129e44a3dd644408a929048dbe051c06f545d763ed6444006ae3c92dce051c08d6d08443ed64440f459547adce051c0b11b11e73cd64440b24d85d3dde051c011f637b23cd64440",-71.513414725,41.673730275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    # stage-5: main block 10.8 x 9.45 m = 35.5 x 31 ft as documented;
    # merged east strip subordinated (low, set back, shed roof), unverified
    s.walls(-10.3,0.5,-7.4,2.05,0,6.2); s.roof_gable(-10.3,0.5,-7.4,2.05,6.2,9.4,axis="u")
    s.walls(-3.4,3.1,2.0,5.6,0,3.2); s.roof_gable(-3.4,3.1,2.0,5.6,3.2,4.8,axis="u")
    s.walls(0.5,10.7,-6.8,0.6,0,2.6); s.roof_shed_v(0.5,10.7,-6.8,0.6,2.6,3.4)
    # stage-2 identity/openings
    for u in (-8.7,-6.3,-1.5,0.0):
        if u<0.4: s.win(((-10.3,-7.4),(0.5,-7.4)),(u+10.3)/10.8,0.95,1.0,3.0)
    for u in (-8.7,-6.3,-3.9,-1.5,0.0):
        s.win(((-10.3,-7.4),(0.5,-7.4)),(u+10.3)/10.8,0.95,3.9,5.9)
    s.win(((-10.3,-7.4),(0.5,-7.4)),(-3.9+10.3)/10.8,1.2,0.1,2.9,"door")
    s.win(((-10.3,-7.4),(0.5,-7.4)),(-3.9+10.3)/10.8,1.1,2.9,3.6,"arch")
    s.box(-4.75,-3.05,-7.75,-7.35,3.6,3.85,mat="trim")
    for v in (-5.2,-0.4):
        s.win(((-10.3,2.05),(-10.3,-7.4)),(2.05-v)/9.45,0.9,1.0,3.0); s.win(((-10.3,2.05),(-10.3,-7.4)),(2.05-v)/9.45,0.9,3.9,5.9)
    s.win(((-10.3,2.05),(-10.3,-7.4)),0.44,0.75,6.9,8.3); s.win(((-10.3,2.05),(-10.3,-7.4)),0.56,0.75,6.9,8.3)
    for u in (-7.5,-3.0,0.0):
        s.win(((0.5,2.05),(-10.3,2.05)),(0.5-u)/10.8,0.9,3.9,5.9); s.win(((0.5,2.05),(-10.3,2.05)),(0.5-u)/10.8,0.9,1.0,3.0)
    s.chimney(-3.4,-2.7,6.0,10.1,w=1.25,mat="wall")  # stage-5: smaller cap
    s.win(((3.1,2.0),(3.1,5.6)),0.5,0.9,1.0,2.5); s.win(((-3.4,5.6),(3.1,5.6)),0.5,0.9,1.0,2.5)
    for u in (3.0,6.0,9.0): s.win(((0.5,-6.8),(10.7,-6.8)),(u-0.5)/10.2,0.9,0.8,2.2)
    # stage-3 materials/refinement
    s.band(-10.3,0.5,-7.4,2.05,0,0.5,mat="accent",off=0.06)
    # stage-5: white trim frames + splayed lintels on every south window
    for u in (-8.7,-6.3,-3.9,-1.5,0.0):
        for _h0,_h1 in ((1.0,3.0),(3.9,5.9)):
            if u==-3.9 and _h0<2: continue
            s.box(u-0.68,u+0.68,-7.60,-7.36,_h1,_h1+0.20,mat="trim")  # splayed lintel
            s.box(u-0.62,u+0.62,-7.56,-7.38,_h0-0.14,_h0,mat="trim")  # sill
            s.box(u-0.60,u-0.46,-7.54,-7.38,_h0,_h1,mat="trim"); s.box(u+0.46,u+0.60,-7.54,-7.38,_h0,_h1,mat="trim")
    # stage-5: broken dentilled pediment, fluted pilasters, fanlight keystone
    _P=__import__('sculpt_lib').P
    for _a,_b,_c in (((-4.9,3.85),(-4.02,4.28),(-4.02,3.85)),((-3.78,3.85),(-3.78,4.28),(-2.9,3.85))):
        s.B.g.triangle("trim",_P(s.T(_a[0],-7.62),_a[1]),_P(s.T(_b[0],-7.62),_b[1]),_P(s.T(_c[0],-7.62),_c[1]))
    for _u0,_u1 in ((-4.78,-4.56),(-3.24,-3.02)): s.box(_u0,_u1,-7.66,-7.36,0,3.85,mat="trim")
    s.box(-4.06,-3.74,-7.70,-7.38,3.55,4.18,mat="trim")  # moulded keystone
    s.box(-3.94,-3.86,-7.56,-7.40,2.9,3.6,mat="trim")  # fanlight centre mullion
    # stage-5: shingle courses on non-front (N/W/E) elevations, clapboard front kept
    for _h in (0.9,1.8,2.7,3.6,4.5,5.4):
        s.seg((0.5,2.05),(-10.3,2.05),_h,_h+0.08,mat="roof",off=0.03)
        s.seg((-10.3,2.05),(-10.3,-7.4),_h,_h+0.08,mat="roof",off=0.03)
        s.seg((0.5,-7.4),(0.5,2.05),_h,_h+0.08,mat="roof",off=0.03)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m ridge 9.4m from 2.5 storeys/photo; Overture height 5.57m not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    import json as _j
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL+[1]
    _p.write_text(_j.dumps(_d,separators=(",",":")))
if __name__=="__main__":
    main()

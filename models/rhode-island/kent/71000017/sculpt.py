#!/usr/bin/env python3
"""Whitmarsh, Col. Micah, House (71000017), East Greenwich, Kent County, RI.
Evidence: 1767-71, 2.5-storey brick (Flemish-like bond) on rubble basement, high gambrel roof, no dormers; four slightly irregular bays across west entrance front, three across rear, two widely spaced windows per floor incl. garret on gable ends.
Evidence: Two externally flush chimneys centred at each gable end rising through peaks; brick belt course, modest eaves/gable cornices, no window trim; Greek Revival entrance with sidelights/entablature (photo 3).
Evidence: Small square one-storey wooden addition at south-east rear corner (rear photo). Photos viewed: rear elevation, SW exterior, entrance detail.
Match: Chosen named candidate 0164152c score 44.9 dist 9.0m area 104.5m2 name-sim 0.56 'Colonel Micah Whitmarsh House' (>=34). Rejected nearer unnamed 804d2ad2 (36.0, 4.0m, 230.6m2) as oversize neighbour to south: name+size+SE-rear ell notch in chosen outline converge on Whitmarsh. Identity: strong (reassignment by name/size).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="71000017"; NAME="Whitmarsh, Col. Micah, House"; GERS="0164152c-4259-4a95-bb93-adfa9057b745"
ANG=-9; EAVE=6.4; TOTAL=10.6
WALL=[0.44, 0.30, 0.25]; ROOF=[0.25, 0.24, 0.23]; ACCENT=[0.14, 0.13, 0.12]; TEXTURE="brick"  # stage-5: desaturated weathered brick
ANCHOR=(-71.44975836666667, 41.6598133)
FOOTPRINTS=[
 {'gersId': '0164152c-4259-4a95-bb93-adfa9057b745', 'version': 2, 'outline': [[-71.4497229, 41.6598561], [-71.4498329, 41.659869], [-71.4498518, 41.6597795], [-71.4497092, 41.6597627], [-71.4497004, 41.6598043], [-71.449733, 41.6598082], [-71.4497229, 41.6598561]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000c9f08e42c8dc51c076c8282a76d444408d8aee0fcadc51c076525f9676d44440fe42345fcadc51c01e8997a773d4444076ad1809c8dc51c072cfa91a73d44440e1bf2fe4c7dc51c04d21a17774d44440a5bbeb6cc8dc51c0fa50589874d44440c9f08e42c8dc51c076c8282a76d44440",-71.44975836666667,41.6598133)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(-7.1,2.2,-4.9,5.1,0,6.4)
    # gambrel roof, ridge along v: steep lower + shallow upper slopes, pentagon gable ends
    for sgn in (-1,1):
        ue=-7.4 if sgn<0 else 2.5; ub=-5.6 if sgn<0 else 0.7
        s.B.roof_quad("roof",(s.T(ue,-5.2),6.4),(s.T(ue,5.4),6.4),(s.T(ub,5.4),8.6),(s.T(ub,-5.2),8.6)) if sgn<0 else s.B.roof_quad("roof",(s.T(ue,5.4),6.4),(s.T(ue,-5.2),6.4),(s.T(ub,-5.2),8.6),(s.T(ub,5.4),8.6))
        s.B.roof_quad("roof",(s.T(ub,-5.2),8.6),(s.T(ub,5.4),8.6),(s.T(-2.45,5.4),10.6),(s.T(-2.45,-5.2),10.6)) if sgn<0 else s.B.roof_quad("roof",(s.T(ub,5.4),8.6),(s.T(ub,-5.2),8.6),(s.T(-2.45,-5.2),10.6),(s.T(-2.45,5.4),10.6))
    # stage-5: pentagon gambrel gable ends matching both roof breaks
    _P=__import__('sculpt_lib').P
    for v in (-4.9,5.1):
        _pts=[(-7.1,6.4),(-5.6,8.6),(-2.45,10.6),(0.7,8.6),(2.2,6.4)]
        for _i in (1,2,3):
            s.B.g.triangle("wall",_P(s.T(_pts[0][0],v),_pts[0][1]),_P(s.T(_pts[_i][0],v),_pts[_i][1]),_P(s.T(_pts[_i+1][0],v),_pts[_i+1][1]))
    s.walls(2.2,4.4,-4.9,-1.4,0,2.7,mat="roof")  # weathered wood; s.roof_shed_u(2.2,4.4,-4.9,-1.4,3.1,2.7)  # stage-5: smaller wooden SE ell
    # stage-2 identity/openings
    for v in (-3.6,-1.2,1.4,3.8):
        s.win(((-7.1,-4.9),(-7.1,5.1)),(v+4.9)/10.0,0.95,3.9,5.9)
        if v!=-1.2: s.win(((-7.1,-4.9),(-7.1,5.1)),(v+4.9)/10.0,0.95,1.0,3.0)
    s.win(((-7.1,-4.9),(-7.1,5.1)),( -1.2+4.9)/10.0,1.05,0.1,3.1,"door")
    # stage-5: Greek Revival sidelights + pilasters flanking entrance
    for _v in (-2.02,-0.38): s.win(((-7.1,-4.9),(-7.1,5.1)),(_v+4.9)/10.0,0.32,0.35,2.9)
    for _v0,_v1 in ((-2.48,-2.24),(-0.16,0.08)): s.box(-7.36,-7.04,_v0,_v1,0,3.15,mat="trim")
    s.box(-7.45,-7.05,-2.25,-0.15,3.1,3.45,mat="trim")
    for v in (-3.4,0.1,3.6):
        s.win(((2.2,5.1),(2.2,-4.9)),(5.1-v)/10.0,0.9,1.0,3.0); s.win(((2.2,5.1),(2.2,-4.9)),(5.1-v)/10.0,0.9,3.9,5.9)
    for u in (-5.4,0.5):
        for v,seg in ((-4.9,((-7.1,-4.9),(2.2,-4.9))),(5.1,((2.2,5.1),(-7.1,5.1)))):
            t=(u+7.1)/9.3 if v<0 else (2.2-u)/9.3
            s.win(seg,t,0.9,1.0,3.0); s.win(seg,t,0.9,3.9,5.9); s.win(seg,0.5,0.8,7.0,8.8)
    s.chimney(-2.45,-4.9,6.0,11.3,w=0.95,mat="wall"); s.chimney(-2.45,5.1,6.0,11.3,w=0.95,mat="wall")  # stage-5: smaller caps
    s.win(((4.4,-4.9),(4.4,-1.4)),0.5,0.9,0.9,2.2); s.steps(((-7.1,-4.9),(-7.1,5.1)),0.37,w=1.8,top=0.35,n=2)
    # stage-3 materials/refinement
    s.band(-7.1,2.2,-4.9,5.1,3.35,3.55,mat="trim",off=0.07)
    s.band(-7.1,2.2,-4.9,5.1,0,0.55,mat="accent",off=0.06)
    s.band(-7.1,2.2,-4.9,5.1,6.15,6.42,mat="trim",off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m (2 storeys) gambrel break 8.6m ridge 10.6m from 2.5 storeys + high gambrel in photos; Overture height 5.6m/3 floors not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    import json as _j
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL+[1]
    _p.write_text(_j.dumps(_d,separators=(",",":")))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Warren United Methodist Church and Parsonage (71000012), Warren, Bristol County, RI.
Evidence: 1844 long 62x78ft gable-roofed two-story church fronting south on Church St, full two-story Greek Revival portico, steeple/spire of modified Georgian elements, sanctuary projects 6ft at north end.
Evidence: Four colossal Doric columns on granite bases rise 32.5ft to architrave/dentil/frieze/cornice/pediment; panelled pilasters divide facade, 9/9 sash ground + two-story compound 9/9 above, heavy molded lintels, pattern continued on sides; flush-board front, clapboard sides; broken-scroll pediment doorway 1958.
Evidence: Steeple three square graduated stages to octagonal cupola-base and small spire with arrow weathervane, termination 130ft from ground; stage1 rusticated with triglyph openings + bell, stage2 panelled pilasters/acroteria below four black clock faces with gold numerals. Photo p.1 viewed (south front). Parsonage (second contributing building, east) not modelled.
Match: Chosen 1ebb0963 score 50.5 dist 5.7m area 602m2 named 'Warren United Methodist Church' name-sim 0.65. Rejected point-in-footprint 31664055 (score 90, 133m2 east) as the parsonage/annex, not the church; rejected 064a1e24 north neighbour and 278fba57 Baptist Church. Identity: confident by name+size.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="71000012"; NAME="Warren United Methodist Church and Parsonage"; GERS="1ebb0963-9cf6-4b4a-b4c3-02586754eeb4"
ANG=-4; EAVE=10.8; TOTAL=39.6
WALL=[0.94, 0.93, 0.89]; ROOF=[0.32, 0.31, 0.3]; ACCENT=[0.15, 0.16, 0.18]; TEXTURE="clapboard"
ANCHOR=(-71.28356515, 41.7302543875)
FOOTPRINTS=[
 {'gersId': '1ebb0963-9cf6-4b4a-b4c3-02586754eeb4', 'version': 2, 'outline': [[-71.2837428, 41.7301568], [-71.2837443, 41.7301399], [-71.283475, 41.7301265], [-71.2834694, 41.7301919], [-71.2834588, 41.7303146], [-71.2834552, 41.7303493], [-71.2834532, 41.7303714], [-71.2837225, 41.7303847], [-71.2837428, 41.7301568]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006e9e8fd728d251c0dc792cc775dd44404a3bdadd28d251c09a00683975dd4440f38e537424d251c0b2b8ffc874dd4440ac9ad65c24d251c0ed269ded76dd4440dcf0603024d251c04a65e5f27add44406578472124d251c00814fb157cdd444094fce31824d251c085775ecf7cdd4440eba86a8228d251c0d8ffef3e7ddd44406e9e8fd728d251c0dc792cc775dd4440",-71.28356515,41.7302543875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(-11.2,7.6,-9.6,13.5,0,10.8); s.roof_gable(-11.2,7.6,-9.6,13.5,10.8,15.2,axis="v")
    s.walls(-6.2,2.6,-9.6,13.5,0,0.01)
    # stage-5: 6ft north sanctuary projection
    s.walls(-7.5,3.9,13.5,15.33,0,8.5); s.roof_gable(-7.5,3.9,13.5,15.33,8.5,11.4,axis="v",over=0.2)
    for u in (-5.0,-1.8,1.4): s.win(((-7.5,15.33),(3.9,15.33)),(u+7.5)/11.4,1.2,1.6,6.8)
    # stage-2 identity/openings
    # stage-5: three bays divided by four pilasters; centre door, one window bay each side (ph-01)
    for u in (-7.7,4.1):
        s.win(((-11.2,-9.6),(7.6,-9.6)),(u+11.2)/18.8,1.4,1.3,4.2)
        s.win(((-11.2,-9.6),(7.6,-9.6)),(u+11.2)/18.8,1.4,5.2,7.3); s.win(((-11.2,-9.6),(7.6,-9.6)),(u+11.2)/18.8,1.4,7.5,9.6)
    s.win(((-11.2,-9.6),(7.6,-9.6)),(-1.8+11.2)/18.8,1.9,0.1,3.9,"door")
    s.win(((-11.2,-9.6),(7.6,-9.6)),(-1.8+11.2)/18.8,1.5,3.95,4.65,"arch")  # fanlight
    s.box(-3.3,-0.3,-9.85,-9.55,4.65,4.9,mat="trim")  # broken-scroll pediment lintel
    for x in (-3.15,-0.45): s.cone(x,-9.7,0.18,4.9,5.35,mat="trim",seg=8)
    for v in (-6.0,-1.0,4.0,9.0):
        for seg in (((-11.2,-9.6),(-11.2,13.5)),((7.6,-9.6),(7.6,13.5))):
            s.win(seg,(v+9.6)/23.1,1.25,1.3,4.2)
            s.win(seg,(v+9.6)/23.1,1.25,5.2,7.3); s.win(seg,(v+9.6)/23.1,1.25,7.5,9.6)
    for u in (-10.6,-4.4,0.8,6.9):
        s.cyl(u,-12.9,0.68,0,0.7,mat="accent",seg=12)  # granite base
        s.column(u,-12.9,0.7,10.3,r=0.55)  # stage-5: colossal Doric thickness
    s.box(-11.7,8.1,-13.6,-9.4,10.3,11.15,mat="trim")  # single pediment = gable below; pyramid removed
    s.box(-4.3,0.7,-10.6,-5.6,13.0,19.5,mat="wall"); s.box(-4.65,1.05,-10.95,-5.25,19.5,20.1,mat="trim")
    s.box(-3.9,0.3,-10.2,-6.0,20.1,25.8,mat="wall"); s.box(-4.25,0.65,-10.55,-5.65,25.8,26.4,mat="trim")
    s.box(-3.5,-0.1,-9.8,-6.4,26.4,31.2,mat="wall"); s.box(-3.85,0.25,-10.15,-6.05,31.2,31.8,mat="trim")
    s.cyl(-1.8,-8.1,1.15,31.8,34.2,seg=8); s.cone(-1.8,-8.1,1.35,34.2,38.9,seg=8)
    s.column(-1.8,-8.1,38.9,39.6,r=0.035,mat="accent"); s.box(-2.25,-1.35,-8.16,-8.04,39.35,39.5,mat="accent")  # arrow weathervane
    # stage-5: openings per stage on all four faces
    for seg in (((-4.3,-10.6),(0.7,-10.6)),((-4.3,-5.6),(0.7,-5.6)),((-4.3,-10.6),(-4.3,-5.6)),((0.7,-10.6),(0.7,-5.6))):
        s.win(seg,0.5,0.9,14.8,18.8,"arch")  # stage 1 bell/triglyph openings
    for seg in (((-3.9,-10.2),(0.3,-10.2)),((-3.9,-6.0),(0.3,-6.0)),((-3.9,-10.2),(-3.9,-6.0)),((0.3,-10.2),(0.3,-6.0))):
        s.win(seg,0.5,1.7,22.2,24.6,"disc")  # stage 2 clock faces, four sides
    for seg in (((-3.5,-9.8),(-0.1,-9.8)),((-3.5,-6.4),(-0.1,-6.4)),((-3.5,-9.8),(-3.5,-6.4)),((-0.1,-9.8),(-0.1,-6.4))):
        s.win(seg,0.5,0.6,27.5,30.0,"arch")  # stage 3 small openings
    for x in (-4.25,0.65):
        for y in (-10.55,-5.65): s.cone(x,y,0.2,20.1,20.75,mat="trim",seg=8)  # acroteria
    s.steps(((-11.2,-9.6),(7.6,-9.6)),(-1.8+11.2)/18.8,w=3.0,top=0.4,n=3)
    # stage-3 materials/refinement
    s.band(-11.2,7.6,-9.6,13.5,10.45,10.82,mat="trim",off=0.12); s.band(-11.2,7.6,-9.6,13.5,0,0.7,mat="accent",off=0.08)
    for u in (-10.8,-4.6,1.0,7.2): s.box(u-0.32,u+0.32,-9.8,-9.56,0.7,10.45,mat="trim")  # four panelled pilasters, three bays
    for v in (-8.5,-3.5,1.5,6.5,11.5):
        s.box(-11.38,-11.18,v-0.3,v+0.3,0.7,10.45,mat="trim"); s.box(7.58,7.78,v-0.3,v+0.3,0.7,10.45,mat="trim")
    s.brackets(((-11.5,-13.55),(7.9,-13.55)),10.3,n=16)
    s.roof_gable(-11.7,8.1,-13.6,-9.4,11.15,13.6,axis="v",over=0.15,mat="trim",gable="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.8m/pediment 13.2m from 32.5ft columns; total 39.6m = documented 130ft spire termination; Overture height 5.89m rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    import json as _j
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="trim": _m["pbrMetallicRoughness"]["baseColorFactor"]=[0.97,0.96,0.94,1]
    _p.write_text(_j.dumps(_d,separators=(",",":")))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Bristol County Courthouse (70000011), Bristol, Bristol County, RI.
Evidence: 1816 stone faced with brick, now stucco with pink-tan painted stone trim, dressed stone quoins/lintels; central portion gabled (ridge east-west), three bays wide, three storeys (third diminished), main entrance west.
Evidence: Extends north and south in two two-storey portions with hipped roofs halved against higher gabled centre; square wooden tower of two railed stages surmounting centre, octagonal belfry/cupola with arched louvred openings and concave conical pagoda roof.
Evidence: Shallow wooden porch at west entrance beneath large rusticated arched Gothick window with colonettes/interlaced mullions; louvred shutters on other windows. Photos pp.1,3 viewed (entrance detail, west facade).
Match: Chosen 0fd919a0 score 30.3 dist 9.7m area 261m2, nearest footprint <=25m on High St frontage, flagged assumptive per rule; L-shaped outline (west block + rear east block) fits courthouse plan. Rejected 90841dec (28.2m) and others as neighbours across street. Identity: assumptive but convergent.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 15 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="70000011"; NAME="Bristol County Courthouse"; GERS="0fd919a0-0f40-46cd-8690-95682ca20569"
ANG=15; EAVE=10.2; TOTAL=17.5
WALL=[0.88, 0.82, 0.72]; ROOF=[0.3, 0.28, 0.26]; ACCENT=[0.16, 0.15, 0.14]; TEXTURE="stucco"
ANCHOR=(-71.27068225, 41.663550375)
FOOTPRINTS=[
 {'gersId': '0fd919a0-0f40-46cd-8690-95682ca20569', 'version': 1, 'outline': [[-71.2708375, 41.6635625], [-71.2707905, 41.6634325], [-71.2706405, 41.6634625], [-71.2706685, 41.6635415], [-71.2705645, 41.6635625], [-71.2705905, 41.6636335], [-71.2706865, 41.6636135], [-71.2706795, 41.6635945], [-71.2708375, 41.6635625]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f241cf6655d151c00e2db29defd444405264ada154d151c0404d2d5bebd44440471e882c52d151c0abcfd556ecd44440ace3f8a152d151c0f70489edeed444405abdc3ed50d151c00e2db29defd44440ee06d15a51d151c0d88349f1f1d44440ff3d78ed52d151c090d78349f1d44440a60c1cd052d151c01aa721aaf0d44440f241cf6655d151c00e2db29defd44440",-71.27068225,41.663550375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(-12.1,0.85,-10.28,4.65,0,7.6)
    s.walls(-12.1,0.85,-6.9,1.2,7.6,10.2); s.roof_gable(-12.1,0.85,-6.9,1.2,10.2,12.4,axis="u")
    s.roof_hip(-12.1,0.85,-10.28,-6.9,7.6,9.4,1.6); s.roof_hip(-12.1,0.85,1.2,4.65,7.6,9.4,1.6)
    s.walls(0.85,9.8,-1.24,6.9,0,7.6); s.roof_hip(0.85,9.8,-1.24,6.9,7.6,10.0,2.6)
    # stage-2 identity/openings
    for v in (-8.6,-5.2,-0.6,2.9):
        s.win(((-12.1,-10.28),(-12.1,4.65)),(v+10.28)/14.93,1.15,1.2,3.4); s.win(((-12.1,-10.28),(-12.1,4.65)),(v+10.28)/14.93,1.15,4.6,7.0)
    s.win(((-12.1,-10.28),(-12.1,4.65)),(-2.85+10.28)/14.93,2.2,4.4,8.6,"gothic")
    s.win(((-12.1,-10.28),(-12.1,4.65)),(-2.85+10.28)/14.93,1.8,0.1,3.4,"door")
    for v in (-5.2,-2.85,-0.6): s.win(((-12.1,-6.9),(-12.1,1.2)),(v+6.9)/8.1,1.0,8.3,9.9)
    for u in (-9.5,-6.0,-2.5):
        s.win(((-12.1,-10.28),(0.85,-10.28)),(u+12.1)/12.95,1.1,1.3,3.4); s.win(((-12.1,-10.28),(0.85,-10.28)),(u+12.1)/12.95,1.1,4.6,7.0)
    for u in (3.2,6.4):
        s.win(((0.85,6.9),(9.8,6.9)),(u-0.85)/8.95,1.1,1.3,3.4); s.win(((0.85,6.9),(9.8,6.9)),(u-0.85)/8.95,1.1,4.6,7.0)
    # stage-5: fenestrate rear/east block (was blank); status unverified, kept subordinate
    for v in (0.6,2.85,5.1):
        s.win(((9.8,-1.24),(9.8,6.9)),(v+1.24)/8.14,1.1,1.3,3.4); s.win(((9.8,-1.24),(9.8,6.9)),(v+1.24)/8.14,1.1,4.6,7.0)
    for u in (3.0,5.5,8.0):
        s.win(((0.85,-1.24),(9.8,-1.24)),(u-0.85)/8.95,1.1,1.3,3.4); s.win(((0.85,-1.24),(9.8,-1.24)),(u-0.85)/8.95,1.1,4.6,7.0)
    for x in (-13.0,): pass
    s.column(-13.15,-4.15,0,3.7,r=0.13); s.column(-13.15,-1.55,0,3.7,r=0.13)
    s.box(-13.45,-12.05,-4.5,-1.2,3.7,4.0,mat="trim"); s.rail(((-13.35,-4.4),(-13.35,-1.3)),4.0,4.8,n=7)
    s.steps(((-12.1,-10.28),(-12.1,4.65)),(-2.85+10.28)/14.93,w=2.2,top=0.4,n=3)
    # stage-5: square wooden tower of TWO graduated railed stages (ph-3)
    s.box(-7.4,-3.8,-4.65,-1.05,12.0,13.5,mat="wall"); s.box(-7.7,-3.5,-4.95,-0.75,13.5,13.75,mat="trim")
    for a,b in [((-7.6,-4.85),(-3.6,-4.85)),((-7.6,-0.85),(-3.6,-0.85)),((-7.6,-4.85),(-7.6,-0.85)),((-3.6,-4.85),(-3.6,-0.85))]:
        s.rail((a,b),13.75,14.35,n=9)
    s.box(-6.9,-4.3,-4.15,-1.55,13.75,14.95,mat="wall"); s.box(-7.15,-4.05,-4.4,-1.3,14.95,15.15,mat="trim")
    for a,b in [((-7.05,-4.3),(-4.15,-4.3)),((-7.05,-1.4),(-4.15,-1.4)),((-7.05,-4.3),(-7.05,-1.4)),((-4.15,-4.3),(-4.15,-1.4))]:
        s.rail((a,b),15.15,15.65,n=7)
    # octagonal belfry, arched louvred opening on each face, concave pagoda roof (two-tier cone)
    s.cyl(-5.6,-2.85,1.05,15.15,16.35,seg=8)
    s.win(((-6.4,-3.88),(-4.8,-3.88)),0.5,0.55,15.4,16.15,"arch"); s.win(((-6.4,-1.82),(-4.8,-1.82)),0.5,0.55,15.4,16.15,"arch")
    s.win(((-6.63,-3.65),(-6.63,-2.05)),0.5,0.55,15.4,16.15,"arch"); s.win(((-4.57,-3.65),(-4.57,-2.05)),0.5,0.55,15.4,16.15,"arch")
    s.cone(-5.6,-2.85,1.5,16.3,16.95,seg=8); s.cone(-5.6,-2.85,0.95,16.85,17.5,seg=8)
    # stage-3 materials/refinement
    s.band(-12.1,0.85,-10.28,4.65,7.35,7.62,mat="trim",off=0.09); s.band(0.85,9.8,-1.24,6.9,7.35,7.62,mat="trim",off=0.09)
    s.band(-12.1,0.85,-10.28,4.65,0,0.6,mat="accent",off=0.07)
    for v in (-8.6,-5.2,-0.6,2.9):  # stage-5: shutters on all west windows, both floors
        for dv in (-0.85,0.85):
            s.box(-12.22,-12.08,v+dv-0.24,v+dv+0.24,4.6,7.0,mat="accent")
            s.box(-12.22,-12.08,v+dv-0.24,v+dv+0.24,1.2,3.4,mat="accent")
        s.box(-12.24,-12.06,v-0.75,v+0.75,7.0,7.22,mat="trim"); s.box(-12.24,-12.06,v-0.75,v+0.75,3.4,3.62,mat="trim")  # lintels
    for v in (-10.28,4.65): s.box(-12.28,-11.92,v-0.18,v+0.18,0.6,7.35,mat="trim")  # quoin strips, west corners
    for v in (-1.24,6.9): s.box(9.62,9.98,v-0.18,v+0.18,0.6,7.35,mat="trim")
    s.brackets(((-13.4,-4.45),(-13.4,-1.25)),3.7,n=7)  # stage-5 porch dentils (ph-1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Centre eave 10.2m/ridge 12.4m/cupola 17.5m from 3 storeys + 2-stage tower in west photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    import json as _j
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="trim": _m["pbrMetallicRoughness"]["baseColorFactor"]=[0.82,0.66,0.55,1]
    _p.write_text(_j.dumps(_d,separators=(",",":")))
if __name__=="__main__":
    main()

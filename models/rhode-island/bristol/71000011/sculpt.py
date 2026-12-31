#!/usr/bin/env python3
"""Church, Benjamin, House (71000011), Bristol, Bristol County, RI.
Evidence: 1908-09 Colonial Revival (Howe and Church), main portion 48x30ft excl. porch facing west set back from Hope St, original rear ell 18x24ft giving T shape; full two stories, hipped roof, four pedimented dormers, three internal brick chimneys, narrow clapboards, wooden quoins, stone foundation full story at rear.
Evidence: West elevation symmetrical five bays, center entrance leaded sidelights + semi-elliptical fanlight, six-over-one sash, louvred shutters, splayed lintels with raised keystones, paired side windows.
Evidence: One-story porch across entire front, half-hipped roof, six Doric columns framing bays, triglyph frieze, rail, urn-capped newels. Photo p.1 viewed (west front + south side). Rear ell not present in Overture footprint; modelled main block only, flagged.
Match: Chosen 0b0b9419 score 24.1 dist 15.9m area 133.3m2 nearest <=25m on Hope St, flagged assumptive; rectangle 10.3x13.2m converges with documented 48x30ft main block (133.8m2) + porch. Rejected 1b44b69d (1013m2 housing block south), 12578322 (141m2 neighbour north-west), 332cd8e2 (293m2 merged south). Identity: assumptive, dimension-convergent.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="71000011"; NAME="Church, Benjamin, House"; GERS="0b0b9419-e6d0-4fdf-9cf9-62e09bad408f"
ANG=4; EAVE=6.9; TOTAL=9.8
WALL=[0.38, 0.34, 0.3]; ROOF=[0.22, 0.21, 0.2]; ACCENT=[0.12, 0.12, 0.13]; TEXTURE="clapboard"
ANCHOR=(-71.27789125, 41.686115)
FOOTPRINTS=[
 {'gersId': '0b0b9419-e6d0-4fdf-9cf9-62e09bad408f', 'version': 2, 'outline': [[-71.2778355, 41.6861775], [-71.2779575, 41.6861715], [-71.2779475, 41.6860525], [-71.2778245, 41.6860585], [-71.2778355, 41.6861775]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bd8a8c0ec8d151c022e010aad4d74440630b410ecad151c040f9bb77d4d7444051a04fe4c9d151c0666b7d91d0d74440c36169e0c7d151c04852d2c3d0d74440bd8a8c0ec8d151c022e010aad4d74440",-71.27789125,41.686115)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(-5.1,5.1,-6.6,6.6,0,6.9); s.roof_hip(-5.1,5.1,-6.6,6.6,6.9,9.8,3.4)
    s.box(-6.9,-5.1,-6.6,6.6,0,0.55,mat="accent")
    # stage-5: original rear ell 18x24ft (5.5x7.3m), T-plan, east of main block
    s.walls(5.1,12.4,-2.75,2.75,0,6.9); s.roof_hip(5.1,12.4,-2.75,2.75,6.9,9.0,1.9)
    s.box(5.05,12.45,-2.82,2.82,0,0.7,mat="trim")  # full-storey stone foundation at rear (ell)
    # stage-2 identity/openings
    for v in (-5.0,-2.5,2.5,5.0):
        s.win(((-5.1,-6.6),(-5.1,6.6)),(v+6.6)/13.2,1.0,1.25,3.35); s.win(((-5.1,-6.6),(-5.1,6.6)),(v+6.6)/13.2,1.0,4.35,6.35)
    s.win(((-5.1,-6.6),(-5.1,6.6)),0.5,1.0,4.35,6.35)
    s.win(((-5.1,-6.6),(-5.1,6.6)),0.5,1.5,0.55,3.15,"door")
    for u in (-3.2,0.0,3.2):
        s.win(((-5.1,-6.6),(5.1,-6.6)),(u+5.1)/10.2,1.0,1.25,3.35); s.win(((-5.1,-6.6),(5.1,-6.6)),(u+5.1)/10.2,1.0,4.35,6.35)
        s.win(((-5.1,6.6),(5.1,6.6)),(u+5.1)/10.2,1.0,1.25,3.35); s.win(((-5.1,6.6),(5.1,6.6)),(u+5.1)/10.2,1.0,4.35,6.35)
    s.dormer(-4.35,-3.4,"W",7.25,w=1.15,h=1.6,depth=1.5); s.dormer(-4.35,3.4,"W",7.25,w=1.15,h=1.6,depth=1.5)
    s.dormer(4.35,-3.4,"E",7.25,w=1.15,h=1.6,depth=1.5); s.dormer(4.35,3.4,"E",7.25,w=1.15,h=1.6,depth=1.5)
    for v in (-6.35,-3.8,-1.25,1.25,3.8,6.35): s.column(-6.55,v,0.55,3.85,r=0.16)
    s.box(-7.0,-5.0,-6.85,6.85,3.85,4.2,mat="trim"); s.roof_hip(-7.0,-5.0,-6.85,6.85,4.2,4.95,0.9)
    s.rail(((-6.75,-6.4),(-6.75,-1.1)),0.55,1.35,n=11); s.rail(((-6.75,1.1),(-6.75,6.4)),0.55,1.35,n=11)
    s.steps(((-5.1,-6.6),(-5.1,6.6)),0.5,w=2.0,top=0.55,n=3)
    s.chimney(1.8,-3.8,8.4,10.5,w=0.85,mat="accent"); s.chimney(1.8,3.8,8.4,10.5,w=0.85,mat="accent")
    s.chimney(9.6,0,8.0,10.5,w=0.85,mat="accent")  # stage-5: third chimney through ell roof
    for v in (-1.6,1.6):
        s.win(((12.4,-2.75),(12.4,2.75)),(v+2.75)/5.5,1.0,1.25,3.35); s.win(((12.4,-2.75),(12.4,2.75)),(v+2.75)/5.5,1.0,4.35,6.35)
    for u in (7.6,10.6):
        s.win(((5.1,-2.75),(12.4,-2.75)),(u-5.1)/7.3,1.0,1.25,3.35); s.win(((5.1,-2.75),(12.4,-2.75)),(u-5.1)/7.3,1.0,4.35,6.35)
        s.win(((5.1,2.75),(12.4,2.75)),(u-5.1)/7.3,1.0,1.25,3.35); s.win(((5.1,2.75),(12.4,2.75)),(u-5.1)/7.3,1.0,4.35,6.35)
    for v in (-5.0,5.0):  # main-block east/rear elevation either side of ell (was blank)
        s.win(((5.1,-6.6),(5.1,6.6)),(v+6.6)/13.2,1.0,1.25,3.35); s.win(((5.1,-6.6),(5.1,6.6)),(v+6.6)/13.2,1.0,4.35,6.35)
    # stage-3 materials/refinement
    s.band(-5.1,5.1,-6.6,6.6,6.6,6.92,mat="trim",off=0.1); s.band(-5.1,5.1,-6.6,6.6,0,0.6,mat="accent",off=0.07)
    for v in (-6.6,6.6):
        for u in (-5.1,5.1): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0.6,6.6,mat="trim")
    for v in (-5.0,-2.5,0,2.5,5.0):
        for dv in (-0.72,0.72): s.box(-5.22,-5.08,v+dv-0.2,v+dv+0.2,4.35,6.35,mat="accent")
        s.box(-5.24,-5.06,v-0.62,v+0.62,6.35,6.55,mat="trim"); s.box(-5.26,-5.04,v-0.11,v+0.11,6.35,6.62,mat="trim")  # splayed lintel + keystone
    for v in (-6.35,-3.8,-1.25,1.25,3.8,6.35):  # triglyph blocks over porch columns
        for dv in (-0.14,0.14): s.box(-7.06,-6.94,v+dv-0.06,v+dv+0.06,3.88,4.17,mat="accent")
    for v in (-6.4,-1.1,1.1,6.4):  # urn-capped newels
        s.box(-6.88,-6.62,v-0.13,v+0.13,0.55,1.5,mat="trim"); s.cone(-6.75,v,0.16,1.5,1.85,mat="trim",seg=8)
    s.win(((-5.1,-6.6),(-5.1,6.6)),0.5,1.5,3.18,3.72,"arch")  # semi-elliptical fanlight
    for v in (-0.98,0.98): s.win(((-5.1,-6.6),(-5.1,6.6)),(v+6.6)/13.2,0.36,0.7,3.05)  # leaded sidelights
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.9m/hip top 9.8m from full two stories + dormered hip in photo; Overture height 4.05m rejected as ML under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    import json as _j
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="trim": _m["pbrMetallicRoughness"]["baseColorFactor"]=[0.96,0.95,0.92,1]
    _p.write_text(_j.dumps(_d,separators=(",",":")))
if __name__=="__main__":
    main()

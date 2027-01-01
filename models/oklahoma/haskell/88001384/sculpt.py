#!/usr/bin/env python3
"""Stigler School Gymnasium--Auditorium (88001384), Fourth and E Sts., Stigler.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok2-4. 1936 Stigler gym/auditorium with classrooms: single story 83x86 ft, rusticated/coursed native sandstone (many black), arched roof except flat over classrooms, Art Deco parapets and pilasters, east entry recessed behind arch, casement panes painted white. Photos 45-A/45-B viewed.
MATCH: score 35.0, dist 5.0 m, area 668.2 m2 vs nomination 83x86 ft=663 m2, margin 13.9; footprint 27.1x24.7 m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 27.1m at 179.2deg, v 24.7m, front facade at +v (inferred where noted).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001384"; NAME='Stigler School Gymnasium--Auditorium'; GERS="feabad10-b6d6-4a26-a0fe-09d2cf8d0444"
ANG=179.20; EAVE=4.5; TOTAL=6.3
U0=-13.53; U1=13.53; V0=-12.35; V1=12.35; CU=-0.000; CV=0.003
WALL=[0.5, 0.43, 0.36, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.82, 0.82, 0.78, 1]; TEXTURE="stone"
ANCHOR=(-95.12801185,35.25846312)
FOOTPRINTS=[{'gersId': 'feabad10-b6d6-4a26-a0fe-09d2cf8d0444', 'version': 4, 'outline': [[-95.1278611, 35.2585731], [-95.1281588, 35.2585765], [-95.1281626, 35.2583531], [-95.1278649, 35.2583498], [-95.1278611, 35.2585731]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008fbb52e02ec857c00b1060ec18a1414074acf7c033c857c0cf81e50819a1414080e4e7d033c857c0fda8e1b611a141409bf342f02ec857c0cdf6329b11a141408fbb52e02ec857c00b1060ec18a14140",-95.12801185,35.25846312)
T,_th=uv_transform(ANG)
_ca,_sa=math.cos(math.radians(-ANG)),math.sin(math.radians(-ANG))
UVPTS=[(x*_ca-y*_sa-CU,x*_sa+y*_ca-CV) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+2,U1-2,V0+1,V1-1,EAVE,TOTAL,axis='u',over=0.2)  # arched gym roof, approximated
    s.box(U0,U0+4.5,V0,V1,EAVE,EAVE+0.35,mat='roof')  # flat classroom wing cap
    # Stage 2: openings/features
    for t in (0.14,0.36,0.68,0.88): s.win(F,t,3.2,1.5,3.7)  # white-painted casement groups
    s.win(F,0.53,1.5,0.15,3.1,'arch')  # recessed arched entry
    for t in (0.25,0.75): s.win(Bk,t,2.6,1.6,3.6)
    s.win(Rt,0.5,1.0,0.15,2.4,'door')
    # Stage 3: materials/refinement
    for u in (U0+0.4,U0+6.5,0,U1-6.5,U1-0.4): s.box(u-0.35,u+0.35,V1,V1+0.28,0,EAVE+0.55,mat='wall')  # pilasters
    s.band(U0,U1,V0,V1,EAVE,EAVE+0.5,mat='wall',off=0.12)  # parapet
    s.box(-1.4,1.4,V1,V1+0.5,EAVE+0.5,EAVE+1.15,mat='wall')  # raised entry parapet block
    s.steps(F,0.53,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.5m/total 6.3m from nomination dims/photo proportion; Overture height 4.936817646026611 noted, not sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

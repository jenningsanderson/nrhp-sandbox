#!/usr/bin/env python3
"""McCurtain, Edmund, House (80003265), NE of Kinta, Kinta.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok2-4. Post-Civil War Edmund McCurtain house: unpainted clapboard, cut nails, small wooden porch with wood-shingled hipped roof, tin hipped main roof with cross gable east-west along back/south, single central stone chimney, numerous double-hung sash windows all around, screen doors north and south (south with sidelights/transom), portions removed from west side. Photos 1-3 viewed (back/side/front).
MATCH: score 34.9, dist 5.1 m, area 150.7 m2, margin 34.9 over next candidate; irregular footprint consistent with altered/partially removed house. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 15.5m at 87.5deg, v 11.9m, front facade at +v (inferred where noted).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80003265"; NAME='McCurtain, Edmund, House'; GERS="99965885-4c6c-462f-9b04-ca30576e14f4"
ANG=87.54; EAVE=3.2; TOTAL=5.6
U0=-7.76; U1=7.76; V0=-5.93; V1=5.93; CU=0.455; CV=-0.758
WALL=[0.45, 0.36, 0.28, 1]; ROOF=[0.72, 0.73, 0.72, 1]; ACCENT=[0.25, 0.2, 0.16, 1]; TEXTURE="wood"
ANCHOR=(-95.16238428,35.12874993)
FOOTPRINTS=[{'gersId': '99965885-4c6c-462f-9b04-ca30576e14f4', 'version': 4, 'outline': [[-95.1623971, 35.1288247], [-95.1624013, 35.1287423], [-95.1624415, 35.1287437], [-95.1624445, 35.1286859], [-95.1623143, 35.1286814], [-95.162307, 35.1288216], [-95.1623971, 35.1288247]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000c75dceb664ca57c061b5e8537d904140fc146cc864ca57c0500eb0a07a904140d880087165ca57c074886eac7a90414091ba9d7d65ca57c069fa91c778904140158b845b63ca57c03f4dd2a1789041405c3ae63c63ca57c05b82e7397d904140c75dceb664ca57c061b5e8537d904140",-95.16238428,35.12874993)
T,_th=uv_transform(ANG)
_ca,_sa=math.cos(math.radians(-ANG)),math.sin(math.radians(-ANG))
UVPTS=[(x*_ca-y*_sa-CU,x*_sa+y*_ca-CV) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.prism(UVPTS,0,EAVE,mat='wall')
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,2.2,over=0.35)
    s.roof_gable(U0+1.0,U1-1.0,V0-0.2,V0+3.2,EAVE+0.4,EAVE+1.7,axis='u',over=0.25)  # south cross gable
    # Stage 2: openings/features
    for t in (0.16,0.34,0.66,0.84): s.win(F,t,0.85,0.9,2.6)
    s.win(F,0.5,1.05,0.15,2.55,'door')
    for t in (0.18,0.38,0.62,0.82): s.win(Bk,t,0.85,0.9,2.6)
    s.win(Bk,0.5,1.15,0.15,2.55,'door')
    for t in (0.3,0.7): s.win(Lf,t,0.85,0.9,2.6); s.win(Rt,t,0.85,0.9,2.6)
    # Stage 3: materials/refinement
    s.box(-1.3,1.3,V1,V1+1.5,0.12,0.3,mat='trim')  # small front porch deck
    for u in (-1.2,1.2): s.column(u,V1+1.35,0.3,2.65,0.07)
    s.roof_hip(-1.55,1.55,V1-0.1,V1+1.7,2.65,3.35,0.7,over=0.15)
    s.chimney(0,0,EAVE,TOTAL+0.55,0.85,mat='accent')  # central stone chimney
    s.steps(F,0.5,w=1.6,top=0.3,n=2)
    # Stage 5 fix (judge largest discrepancy)
    for t in (0.08,0.25,0.42,0.58,0.75,0.92): s.win(F,t,0.85,0.9,2.6); s.win(Bk,t,0.85,0.9,2.6)
    for t in (0.18,0.5,0.82): s.win(Lf,t,0.85,0.9,2.6); s.win(Rt,t,0.85,0.9,2.6)
    s.box(-1.75,1.75,V1,V1+1.9,0.1,0.32,mat='trim')
    for u in (-1.6,1.6): s.column(u,V1+1.72,0.3,2.72,0.1)
    s.roof_hip(-1.95,1.95,V1-0.1,V1+2.05,2.72,3.5,0.8,over=0.15)
    s.win(F,0.44,0.42,0.35,2.45); s.win(F,0.56,0.42,0.35,2.45)  # sidelights
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.6m from nomination dims/photo proportion; Overture height 5.590794563293457 noted, not sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

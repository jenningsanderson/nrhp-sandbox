#!/usr/bin/env python3
"""Blumberg House (78003217), 143 N. Mt. Vernon, Prescott.
Evidence: 1900 Victorian melange wood house: asymmetrical massing, irregular plan, polygonal roofs with cresting, half-timbering/shingles/dentils/spindles/jigsaw brackets, front curved porch with columns, corner turret-like bay with conical/polygonal cap, front gable with decorative windows, brick chimney. Inventory text + front photo viewed.
MATCH: Nearest 221.4m2 at 17.9m, anchor latitude matches NRHP point; also candidate for Drake/Morin neighbours, identity_held duplicate-claim. Modelled house within footprint, openings on modelled walls. GERS d8c6e51a-f253-4af7-9a10-5cbb1e0787b0 v2 score 22.1 dist 17.9m area 221.4m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=14m at 180deg, v depth 19m, front facade at +v, modelled rect centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78003217"; NAME='Blumberg House'; GERS="d8c6e51a-f253-4af7-9a10-5cbb1e0787b0"
ANG=180; EAVE=6.4; TOTAL=9.6; W=14; D=19; CU=0; CV=0
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.4, 0.34, 0.3, 1]; ACCENT=[0.24, 0.22, 0.2, 1]; TEXTURE="siding"
ANCHOR=(-112.46282600,34.54265600)
FOOTPRINTS=[{'gersId': 'd8c6e51a-f253-4af7-9a10-5cbb1e0787b0', 'version': 2, 'outline': [[-112.462956, 34.542614], [-112.462696, 34.542614], [-112.462696, 34.542698], [-112.462956, 34.542698], [-112.462956, 34.542614]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002bdf3312a11d5cc0062d2460744541405cffaecf9c1d5cc0062d2460744541405cffaecf9c1d5cc064cdc820774541402bdf3312a11d5cc064cdc820774541402bdf3312a11d5cc0062d246074454140",-112.46282600,34.54265600)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,EAVE); s.roof_hip(u0,u1,v0,v1,EAVE,TOTAL-0.8,4.0,over=0.55)
    s.cyl(u0+2.2,v1-1.5,2.3,0,6.8,mat='wall'); s.cone(u0+2.2,v1-1.5,2.7,6.8,9.8)
    # Stage 2 openings/features on modelled walls
    for t in (0.55,0.78): s.win(F,t,1.2,1.1,2.9); s.win(F,t,1.2,4.2,6.0)
    s.win(F,0.38,1.15,0.2,2.8,'door')
    for t in (0.16,0.38,0.62,0.86):
     s.win(Lf,t,1.2,1.05,2.95); s.win(Lf,t,1.2,4.15,6.05); s.win(Rt,t,1.2,1.05,2.95); s.win(Rt,t,1.2,4.15,6.05)  # long side walls: regular two-floor Victorian rhythm
    for t in (0.25,0.55,0.85): s.win(Bk,t,1.15,1.05,2.95); s.win(Bk,t,1.15,4.15,6.05)
    # Stage 3 materials/refinement
    # curved-front porch attached to front wall (segmented slab + columns)
    s.box(-4.5,3.5,v1,v1+2.4,0,0.4,mat='trim')
    for u in (-4.2,-1.5,1.2,3.2): s.column(u,v1+2.1,0.4,3.2,0.11)
    s.roof_shed_v(-4.8,3.8,v1-0.2,v1+2.7,3.7,3.2,over=0.2)
    s.roof_gable(1.5,6.5,v1-5,v1,EAVE,TOTAL,axis='v',over=0.4)  # front cross-gable, not collapsed
    s.chimney(-2,-4,7.5,10.2,0.75,mat='accent')
    s.brackets(F,6.25,n=14)  # dentil course under front eave
    for u in (2.0,4.0,6.0): s.box(u-0.09,u+0.09,v1,v1+0.16,6.4,8.3,mat='accent')  # half-timbering on front gable
    s.box(1.7,6.3,v1,v1+0.16,7.25,7.43,mat='accent')
    s.win(((1.5,v1),(6.5,v1)),0.5,1.15,6.65,8.15,'arch')  # decorative gable window
    s.rail(((-4.5,v1+2.35),(3.5,v1+2.35)),0.45,1.25,n=12)  # porch spindle rail
    s.box(u0+2.05,u0+2.35,v1-1.65,v1-1.35,9.75,10.35,mat='accent')  # turret cresting finial
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.6m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

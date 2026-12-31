#!/usr/bin/env python3
"""Otis House (78003245), 113 N. Pleasant, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. 1877 frame Gothic Revival influence, two-story, originally L-shaped plan long axis perpendicular to street presenting gable as major feature, pointed Gothic window in front gable and side gables, main facade bay window and simple entry porch, curved brackets under eaves, steeply pitched roof. Photo viewed: steep cross-gables, Gothic windows, bay+porch.
MATCH: Chosen d7292ae9 (score 16.0, dist 24.0m, area 353.6m2, L-shaped 7-vertex outline matching text L-plan, east side N Pleasant = odd 113, centroid latitude aligns NRHP point). Duplicate claims Clark 109/Martin 125: Martin assigned e97b60e9 north; Clark (other tranche) may claim this L footprint - duplicate risk flagged for coordinator. identity_held; footprint large, may include additions/merged mass. Anchor = footprint ring vertex-mean (-112.46417433,34.54207800), never NRHP point [-112.46454318699995, 34.54210958600004].
Frame: u along front facade (W=17.47m), v depth (D=23.38m), front facade at +v, ANG=90deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003245"; NAME="Otis House"; GERS="d7292ae9-3087-4aad-a46b-a1c953429f8a"
ANG=90; EAVE=6.0; TOTAL=10.2; W=17.465; D=23.382
U0=-8.954; U1=8.512; V0=-13.326; V1=10.056
WALL=[0.78, 0.72, 0.63, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.24, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-112.46417433,34.54207800)
FOOTPRINTS=[
 {'gersId': 'd7292ae9-3087-4aad-a46b-a1c953429f8a', 'version': 2, 'outline': [[-112.464284, 34.541997], [-112.464029, 34.541997], [-112.464029, 34.542155], [-112.46421, 34.542155], [-112.46421, 34.542082], [-112.464284, 34.542082], [-112.464284, 34.541997]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000097033dd4b61d5cc0dbc35e286045414051d9b0a6b21d5cc0dbc35e286045414051d9b0a6b21d5cc0732ec55565454140791edc9db51d5cc0732ec55565454140791edc9db51d5cc009e066f16245414097033dd4b61d5cc009e066f16245414097033dd4b61d5cc0dbc35e2860454140",-112.46417433,34.54207800)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: shrink oversize L footprint (17.5x23.4m) to 12.6x16.2m modelled L inside it;
    # steep front gable dominant, larger Gothic windows, bay + entry porch. Front west=+v.
    A0=U0+2.2; A1=A0+12.6; B1=V1-1.2; B0=B1-16.2
    s.walls(A0,A0+7.0,B0,B1,0,6.0)  # south front-gable arm
    s.roof_gable(A0,A0+7.0,B0,B1,6.0,10.2,axis='v',over=0.5)
    s.walls(A0+7.0,A1,B0,B1-5.2,0,6.0)  # north block, recessed front
    s.roof_gable(A0+7.0,A1,B0,B1-5.2,6.0,9.6,axis='v',over=0.5)
    Fs=((A0,B1),(A0+7.0,B1))
    s.win(Fs,0.74,1.2,0.4,2.75,'door')
    s.win(Fs,0.5,1.25,3.95,5.75)
    s.win(Fs,0.5,1.35,6.7,9.35,'gothic')
    Fn=((A0+7.0,B1-5.2),(A1,B1-5.2))
    for t in (0.3,0.7):
        s.win(Fn,t,1.1,0.95,2.9); s.win(Fn,t,1.05,3.95,5.7)
    for seg in (((A0,B0),(A0,B1)),((A1,B1-5.2),(A1,B0))):
        for t in (0.25,0.55,0.82):
            s.win(seg,t,1.0,0.95,2.9)
        s.win(seg,0.55,1.0,3.95,5.7)
    s.win(((A0,B0),(A0,B1)),0.72,1.25,6.6,9.1,'gothic')
    s.win(((A1,B1-5.2),(A1,B0)),0.72,1.2,6.5,8.9,'gothic')
    BkM=((A1,B0),(A0,B0))
    s.win(BkM,0.35,1.0,3.95,5.7); s.win(BkM,0.65,1.1,0.35,2.6,'door')
    # two-storey bay on main facade + entry porch, attached to front wall
    s.box(A0+0.7,A0+3.6,B1-0.05,B1+0.85,0.4,5.75,mat='wall')
    Bf=((A0+0.7,B1+0.85),(A0+3.6,B1+0.85))
    s.win(Bf,0.5,1.85,0.98,2.95); s.win(Bf,0.5,1.85,4.0,5.55)
    s.box(A0+0.5,A0+3.8,B1-0.12,B1+0.98,5.75,6.02,mat='roof')
    for u in (A0+4.5,A0+6.6):
        s.column(u,B1+0.62,0.4,3.15,0.13)
    s.box(A0+4.2,A0+6.9,B1-0.1,B1+0.9,3.15,3.42,mat='roof')
    s.brackets(Fs,5.8,n=9); s.brackets(Fn,5.8,n=7)
    s.band(A0,A0+7.0,B0,B1,5.68,6.0,mat='trim',off=0.09)
    s.steps(Fs,0.74,w=2.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 10.2m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

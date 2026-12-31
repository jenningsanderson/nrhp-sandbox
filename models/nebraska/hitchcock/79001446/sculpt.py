#!/usr/bin/env python3
"""St. Paul's Methodist Protestant Church (79001446), S of Culbertson on NE 17, Culbertson.
Evidence: 1900 stone church, faces south, gable-roofed rectangular speckled-rubble building; centered south entrance, double doors+two-pane transom, smooth lintel, low stone stoop; upper south gable imbricated shingles with oculus/plaque; brick stove chimney beside ridge; three double-hung sash windows each side wall; two rear windows slightly higher, rear upper weatherboarded. Photos 1-3 viewed (south/east, side, stone detail).
MATCH: score 28.0, dist 12.0m, area 86.6m2, nearest by 53m over next candidate (65m); below 34 and no road-name evidence in match data, so assumptive nearest<=25m, identity_held. 8x11m rectangle fits small stone church in photos.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 2.0deg; model rect u -4.0..4.0, v -5.5..5.5 metres in that frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001446"; NAME="St. Paul's Methodist Protestant Church"; GERS="2765b2b3-8709-483b-840e-a555bac58c77"
ANG=2.0; EAVE=3.4; TOTAL=6.4
U0,U1,V0,V1=-4.0,4.0,-5.5,5.5
WALL=[0.72, 0.66, 0.55, 1]; ROOF=[0.62, 0.6, 0.56, 1]; ACCENT=[0.25, 0.24, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-100.81550950,40.11440913)
FOOTPRINTS=[{'gersId': '2765b2b3-8709-483b-840e-a555bac58c77', 'version': 1, 'outline': [[-100.8154658, 40.1144598], [-100.8155586, 40.1144569], [-100.8155532, 40.1143584], [-100.8154604, 40.1143614], [-100.8154658, 40.1144598]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006a807797303459c075da649ea60e44402ebeb21c323459c099261186a60e44407b890c06323459c0ee02ca4ba30e4440b84bd180303459c05f76f464a30e44406a807797303459c075da649ea60e4440",-100.81550950,40.11440913)
T,_th=uv_transform(ANG)
S=((U0,V0),(U1,V0)); N=((U1,V1),(U0,V1)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.35,gable='trim')
    # Stage 2: openings/features
    s.win(S,0.5,1.3,0.25,2.7,'door')
    for t in (0.22,0.5,0.78):
     s.win(W,t,0.85,1.2,2.9); s.win(E,t,0.85,1.2,2.9)
    for t in (0.32,0.68): s.win(N,t,0.85,1.5,3.1)
    # Stage 3: materials/refinement
    s.win(S,0.5,0.55,4.7,5.3,'disc')
    s.box(-1.1,1.1,V0-0.12,V0+0.02,2.75,3.0,mat='trim')
    s.steps(S,0.5,w=1.8,top=0.3,n=2)
    s.chimney(0.9,2.6,5.2,7.0,0.55,mat='accent')
    s.band(U0,U1,V0,V1,3.25,3.42,mat='trim',off=0.05)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.4m from photo proportion vs 8m-wide facade; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

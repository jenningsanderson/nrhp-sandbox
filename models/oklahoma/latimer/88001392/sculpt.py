#!/usr/bin/env python3
"""Ash Creek School (88001392), Off Ash Creek Rd., Wilburton, Oklahoma.
Evidence: Section 7 + Photo viewed: 1936 WPA Ash Creek one-room school, single-story rectangular 33x22ft cut/coursed native sandstone crude masonry, front door recessed behind archway covered small porch, wood sash windows concrete sills reaching eaves (tall side windows photo), gable roof, chimney photo.
MATCH: score 90.0 point-in-footprint dist 0.0m area 87.9m2 margin 90.0; footprint 11.2x7.9m vs documented 10.1x6.7m - good fit. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -3.1deg, modelled rect u[-5.6,5.6] v[-3.9,3.9] (footprint u[-5.6,5.6] v[-3.9,3.9]), eave 3.5m total 5.6m.
Held: awaiting independent judge. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="88001392"; NAME='Ash Creek School'; GERS="c5cf6b63-1190-44ee-81cc-59a3c8edac1d"
ANG=-3.1; EAVE=3.5; TOTAL=5.6
WALL=[0.58, 0.5, 0.42, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="stone"
ANCHOR=(-95.387840,35.011755)
FOOTPRINTS=[{'gersId': 'c5cf6b63-1190-44ee-81cc-59a3c8edac1d', 'version': 4, 'outline': [[-95.3878984, 35.0117933], [-95.3879031, 35.0117221], [-95.387781, 35.0117167], [-95.3877763, 35.0117879], [-95.3878984, 35.0117933]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ed8acf53d3d857c0ede75e718281414017218667d3d857c0fa111a1c80814140a7406667d1d857c095a8cdee7f8141407daaaf53d1d857c0887e124482814140ed8acf53d3d857c0ede75e7182814140",-95.387840,35.011755)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-5.6,5.6,-3.9,3.9
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    for t in (0.22,0.5,0.78): s.win(F,t,1.15,0.9,3.35); s.win(B,t,1.15,0.9,3.35)  # tall sash to eaves
    s.win(R,0.5,1.15,0.2,2.8,'arch')  # recessed arched front door R=+u (photo front)
    s.win(L,0.5,0.95,1.2,3.0)
    # Stage 3: materials/refinement
    s.box(U1,U1+1.3,-1.5,1.5,2.95,3.25,mat='roof')  # small entry porch roof
    for v in (-1.25,1.25): s.column(U1+1.05,v,0,3.0,0.11,mat='accent')
    s.chimney(U0+2.2,0,4.6,6.2,0.65); s.band(U0,U1,V0,V1,0,0.5,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 5.6m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

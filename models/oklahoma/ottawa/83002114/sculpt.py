#!/usr/bin/env python3
"""Coleman Theatre (83002114), 1st and Main Sts., Miami, Oklahoma.
Evidence: Section 7 + Photos 1-2 viewed: 1929 Coleman Theatre, buff stucco Spanish Colonial Revival east/south street facades, eastern half two stories flat roof ornate parapets, western half three stories red-tile low gable roof, east facade theatre entrance south end + storefronts with pilaster columns/glazed tile bases, two curvilinear gables second floor, compound arched windows with terra-cotta ornament, 14 lintel windows, south twin bell towers red-tile hip roofs with arched openings/balconets, nine rejas with finials between towers, marquee.
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 1295.3m2, margin 73.3; footprint 39.8x33.4m theatre block (east 2-story/west 3-story split modelled). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.7deg, modelled rect u[-19.8,20.0] v[-17.0,16.5] (footprint u[-19.8,20.0] v[-17.0,16.5]), eave 10.6m total 13.4m.
Held: awaiting independent judge; bell towers/marquee simplified. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="83002114"; NAME='Coleman Theatre'; GERS="78ad028c-ffc2-46a7-9c8a-1413dfc27072"
ANG=0.7; EAVE=10.6; TOTAL=13.4
WALL=[0.82, 0.76, 0.64, 1]; ROOF=[0.52, 0.26, 0.18, 1]; ACCENT=[0.88, 0.84, 0.74, 1]; TEXTURE="stucco"
ANCHOR=(-94.877841,36.876012)
FOOTPRINTS=[{'gersId': '78ad028c-ffc2-46a7-9c8a-1413dfc27072', 'version': 1, 'outline': [[-94.8776213, 36.8758612], [-94.8776187, 36.8761637], [-94.8780612, 36.8761594], [-94.8780612, 36.8758654], [-94.8776213, 36.8758612]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000797187f22ab857c0ecea44381c704240eab69fe72ab857c09fb8d22126704240bd789a2732b857c09f8ac0fd25704240bd789a2732b857c05759805b1c704240797187f22ab857c0ecea44381c704240",-94.877841,36.876012)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-19.8,20.0,-17.0,16.5
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,7.6)  # two-story eastern/base block
    s.walls(U0,U0+19,V0,V1,7.6,EAVE); s.roof_gable(U0,U0+19,V0,V1,EAVE,TOTAL-1.2,axis='v',over=0.35)  # three-story western half, red tile
    s.box(U0+19,U1,V0,V1,7.6,8.15,mat='wall')  # eastern parapet/flat roof
    # Stage 2: openings/features
    s.win(R,0.16,2.6,0.2,3.6,'door')  # theatre entrance SE (R=+u east)
    for t in (0.36,0.52,0.68,0.84): s.win(R,t,2.8,0.6,3.6)  # storefronts
    for t in (0.12,0.26,0.4,0.54,0.68,0.82,0.94): s.win(R,t,1.15,4.6,6.9)
    s.win(R,0.16,2.2,4.3,7.3,'arch'); s.win(R,0.88,1.7,4.5,7.1,'arch')  # compound arched windows under curvilinear gables
    for t in (0.15,0.3,0.45,0.6,0.75,0.9): s.win(B,t,1.2,1.0,3.4); s.win(B,t,1.2,4.6,6.9); s.win(F,t,1.2,4.6,6.9)
    # Stage 3: materials/refinement
    s.box(U1,U1+2.6,V0+1.5,V0+9.5,3.7,4.15,mat='accent')  # marquee
    for v in (V0+3,V1-3):
        s.walls(U0+1,U0+5.2,v-2.1,v+2.1,EAVE,12.3); s.roof_hip(U0+1,U0+5.2,v-2.1,v+2.1,12.3,TOTAL+0.9,inset=1.9,over=0.3)  # twin bell towers, south-west in frame approx
    s.box(U1-0.25,U1+0.35,V0+3.5,V0+8.5,7.6,9.7,mat='wall'); s.box(U1-0.25,U1+0.35,V1-7.5,V1-3.5,7.6,9.1,mat='wall')  # curvilinear gable masses (stepped approx)
    s.band(U0,U1,V0,V1,7.25,7.6,mat='trim',off=0.14); s.band(U0,U1,V0,V1,3.85,4.15,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.6m/total 13.4m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

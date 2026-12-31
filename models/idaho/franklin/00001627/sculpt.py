#!/usr/bin/env python3
"""Relic Hall (00001627), 111 E. Main St., Franklin, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-5).
1937 one-story Rustic peeled-log hall, 70x40 ft, side-gabled cedar-shingle roof with exposed log rafter ends, raised river-rock/concrete foundation with cement water table, symmetrical south front: four sets of paired double-hung windows (two each side of center entrance), projecting entrance gable on log-pole porch (three 10-in poles each corner on cobblestone bases), pair of half-log doors with transoms, 'Relic Hall 1937' sign in entrance gable (lettering not modelled), identical east/west gable ends with central paired sash below smaller paired fixed windows, three paired windows on north rear. Photo 1 (south front) viewed.
MATCH: Chosen GERS is Overture-named 'Franklin Relic Hall', corrected score 54.0, dist 3.2 m, area 271.2 m2, 23.9x11.6 m vs nomination 70x40 ft (21.3x12.2 m) plus porch; margin over next candidate (29.9). NOTE: supplied idaho-matches.json scores/distances are systematically shifted ~118 m SE (shapely scale-origin bug in match_from_cache.py); all scores/distances in this tranche were recomputed from the same Overture 2026-12-16.0 cache (overture-idaho-part39.json) against the NRHP point.
Anchor = footprint ring vertex-mean, never NRHP point. Frame ANG=0: u=east, v=north (m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00001627"; NAME="Relic Hall"; GERS="d2857e25-bfbb-4cda-855f-40d43be864de"
ANG=0.0; EAVE=3.4; TOTAL=6.4
WALL=[0.42, 0.32, 0.22, 1]; ROOF=[0.45, 0.38, 0.3, 1]; ACCENT=[0.75, 0.72, 0.66, 1]; TEXTURE="clapboard"
ANCHOR=(-111.8008755, 42.0173885)
FOOTPRINTS=[
 {'gersId': "d2857e25-bfbb-4cda-855f-40d43be864de", 'version': 2, 'outline': [[-111.800732, 42.017441], [-111.80102, 42.017439], [-111.801019, 42.017336], [-111.800731, 42.017338], [-111.800732, 42.017441]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000015376e313ff35bc0054eb6813b02454048dc63e943f35bc06556ef703b024540601e32e543f35bc09085e810380245402d793c2d3ff35bc0317daf213802454015376e313ff35bc0054eb6813b024540",-111.8008755,42.0173885)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-11.95,11.95,-5.8,5.8
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1)); SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.55)
    s.walls(-2.6,2.6,V0-0.0,V0+2.2,0,3.1,sides="EW")
    s.roof_gable(-2.6,2.6,V0-1.9,V0+2.2,3.1,5.2,axis="v",over=0.35)
    for u in (-9.2,-6.4,6.4,9.2): s.win(SEG_S,(u-U0)/(U1-U0),1.9,1.15,2.95)
    s.win(SEG_S,0.5,2.2,0.55,3.05,"door")
    for seg in (SEG_E,SEG_W):
        s.win(seg,0.42,0.85,1.1,2.7); s.win(seg,0.58,0.85,1.1,2.7)
        s.win(seg,0.42,0.7,3.9,4.7); s.win(seg,0.58,0.7,3.9,4.7)
    for t in (0.22,0.5,0.78): s.win(SEG_N,t,1.9,1.15,2.95)
    s.band(U0,U1,V0,V1,0,0.95,mat="accent",off=0.09)
    for u in (-2.45,2.45):
        for v in (V0-1.55,V0-0.85,V0-0.15): s.column(u,v,0.55,3.1,0.13)
        s.box(u-0.45,u+0.45,V0-1.85,V0+0.15,0,0.55,mat="accent")
    s.steps(SEG_S,0.5,w=3.0,top=0.55,n=3)
    s.brackets(((U0,V0-0.45),(U1,V0-0.45)),EAVE,n=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.4m from nomination form, story count and photo proportion; Overture height used as cross-check only.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

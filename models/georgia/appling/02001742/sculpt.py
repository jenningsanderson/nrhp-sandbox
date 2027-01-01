#!/usr/bin/env python3
"""Bank of Surrency (02001742), 80 Hart St., Surrency.
Evidence: 1911 one-story rectangular brick bank, flat roof, slight stepped parapet with round blind arches along cornice, unpainted brick, cast-concrete coping/lintels/sills/water table, square hood with enlarged keystone and two 1911 medallions on front, central double door flanked by narrow windows in photo 1, side windows with square hoods photos 2. Photos 1-2 viewed.
MATCH: Chosen nearest score 30.1, dist 9.9m, area 276.1m2; assumptive <=25m, identity_held, margin only 0.4 over 93.4m2 rectangle east which is too shallow for the deep side elevation in photo 2; chosen 11.1m front x 21.7m depth fits front/side proportions, west-front notch flagged. Anchor = footprint ring vertex-mean, never NRHP point [-82.19852136999998, 31.72445601800007].
Frame: u at -20.9deg (front-facade direction), v depth; main rect u -3.0..8.2, v -9.1..12.6 m from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="02001742"; NAME='Bank of Surrency'; GERS="e193551f-9b2b-44c3-b014-2fe5bf6332df"
ANG=-20.9; EAVE=4.6; TOTAL=5.6
WALL=[0.58, 0.34, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-82.19855500,31.72464800)
FOOTPRINTS=[{'gersId': 'e193551f-9b2b-44c3-b014-2fe5bf6332df', 'version': 2, 'outline': [[-82.198619, 31.724581], [-82.198509, 31.724545], [-82.198427, 31.724728], [-82.198558, 31.724771], [-82.198619, 31.724635], [-82.198598, 31.724628], [-82.198619, 31.724581]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004f57772cb68c54c0904df2237eb93f408cbd175fb48c54c0f67af7c77bb93f402de92807b38c54c0d87e32c687b93f40fd169d2cb58c54c0d7169e978ab93f404f57772cb68c54c07689eaad81b93f4044c362d4b58c54c011c4793881b93f404f57772cb68c54c0904df2237eb93f40",-82.19855500,31.72464800)
T,_th=uv_transform(ANG)
F=((-3.0, -9.1), (8.2, -9.1)); Bk=((8.2, 12.6), (-3.0, 12.6)); Lf=((-3.0, -9.1), (-3.0, 12.6)); Rt=((8.2, 12.6), (8.2, -9.1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-3.0,8.2,-9.1,12.6,0,EAVE); s.box(-2.8,8.0,-8.9,12.4,EAVE,4.78,mat='roof')  # flat roof behind parapet
    s.walls(-5.1,-3.0,-3.5,12.6,0,EAVE)
    # Stage 2: openings/features
    s.win(F,0.5,1.9,0.25,3.1,'door'); s.win(F,0.16,0.95,1.0,3.0); s.win(F,0.84,0.95,1.0,3.0)
    for t in (0.10,0.28,0.46,0.64,0.82,0.94):
        s.win(Lf,t,1.15,1.0,3.25); s.win(Rt,t,1.15,1.0,3.25)
        for seg in (Lf,Rt): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,1.55,[(-.5,3.28),(.5,3.28),(.5,3.52),(-.5,3.52)],"trim",0.08)  # square hoods
    s.win(Bk,0.5,1.1,0.25,2.6,'door')
    # Stage 3: materials/refinement
    s.band(-3.0,8.2,-9.1,12.6,4.25,4.6,mat='trim',off=0.09)
    s.band(-3.0,8.2,-9.1,12.6,4.6,4.92,mat='wall',off=0.04); s.band(-3.0,8.2,-9.1,12.6,4.92,5.06,mat='trim',off=0.10)  # parapet+coping
    s.box(-0.6,5.8,-9.78,-9.05,4.6,5.28,mat='wall'); s.box(0.7,4.5,-9.82,-9.05,5.28,TOTAL,mat='wall')  # stepped front parapet
    s.box(-0.6,5.8,-9.85,-9.05,5.18,5.32,mat='trim')
    for u in (-1.9,0.4,2.6,4.8,7.0): s.win(F,(u+3.0)/11.2,0.85,3.72,4.48,'arch',mat='wall')  # blind-arch cornice
    s.win(F,0.30,0.72,3.30,4.02,'disc',mat='trim'); s.win(F,0.70,0.72,3.30,4.02,'disc',mat='trim')  # 1911 medallions
    s.box(0.9,4.3,-9.62,-9.05,3.12,3.48,mat='trim'); s.box(2.35,2.85,-9.72,-9.05,2.95,3.62,mat='trim')  # square hood + enlarged keystone; s.steps(F,0.5,w=2.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.6m from nomination form, photo proportion and footprint height 4.183088779449463; see README.",photo_credit="NRHP nomination Photos PDF" if "02001742" not in ("80000965","80000984") else "NRHP nomination Text PDF (photos not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

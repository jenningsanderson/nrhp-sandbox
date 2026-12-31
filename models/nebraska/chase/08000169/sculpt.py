#!/usr/bin/env python3
"""Wauneta Roller Mills (08000169), 112 S. Arapahoe, Wauneta.
Evidence: Three contributing buildings: mill (1925, ell-shaped, galvanized-steel clad, several gables, original two-story gambrel-roofed barn-like mill on north side of ell, concrete foundation, loading dock south, minimal windows mainly attic gable ends, metal roof, basement+two milling floors+elevator heads in attic, 1962 one-story stucco mansard-roof office at east end, newer warehouse NW corner), 1929 clay-tile bungalow house north of mill, hipped-roof garage/shop NW of house. Photos PDF not digitized; text only. House/garage not separately modeled.
MATCH: score 39.3 dist 0.7m but footprint is merged 2112.2m2 cross-shaped complex outline (78x64m) - footprintProblem too-big/merged, identity_held. Modeled as multi-mass industrial complex filling the outline arms (central/east-west/north/south gabled masses + east mansard office); which arm is house/garage/warehouse cannot be separated from match data, flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg; model rect u -39.5..38.7, v -30.7..33.3 metres in that frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08000169"; NAME="Wauneta Roller Mills"; GERS="ec391f6a-1b53-41c6-8123-8aa2f605b55a"
ANG=0.0; EAVE=7.2; TOTAL=11.7
U0,U1,V0,V1=-39.5,38.7,-30.7,33.3
WALL=[0.68, 0.7, 0.71, 1]; ROOF=[0.45, 0.47, 0.48, 1]; ACCENT=[0.55, 0.32, 0.22, 1]; TEXTURE="stucco"  # accent=clay-tile house (fix); mill wall=galvanized grey, trim=white/stucco
ANCHOR=(-101.37529347,40.41294303)
FOOTPRINTS=[{'gersId': 'ec391f6a-1b53-41c6-8123-8aa2f605b55a', 'version': 2, 'outline': [[-101.3753942, 40.4128625], [-101.375395, 40.4126656], [-101.375216, 40.4126652], [-101.3752151, 40.4128711], [-101.3748377, 40.4128702], [-101.3748371, 40.4130076], [-101.3751544, 40.4130083], [-101.3751534, 40.4132435], [-101.3754002, 40.4132441], [-101.3754011, 40.413007], [-101.3757584, 40.4130079], [-101.375759, 40.4128634], [-101.3753942, 40.4128625]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000eb066575065859c0569fabadd83444403e05c078065859c09417f439d2344440e63bf889035859c041199936d2344440c9dd3186035859c055fbcff5d8344440b4b34357fd5759c01a3f43eed8344440f574bf54fd5759c0ee7fdb6edd344440d5bc9987025859c000bdba74dd344440edfe6783025859c06de4ba29e53444405c7a8f8e065859c0ea61c32ee53444407ad85592065859c07102d369dd344440a0ccf56c0c5859c0acbe5f71dd3444405f0b7a6f0c5859c0915b38b5d8344440eb066575065859c0569fabadd8344440",-101.37529347,40.41294303)
T,_th=uv_transform(ANG)
S=((U0,V0),(U1,V0)); N=((U1,V1),(U0,V1)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Fix round: NO silo (invented, removed). Three contributing buildings
    # separated within the merged outline; arm assignment inferred from text
    # (house north of mill, garage NW of house, office east end) and flagged.
    # --- Mill: ell-shaped galvanized-steel mass, EW bar + south leg
    s.walls(-39.5,29.0,-8.8,7.2,0,7.2)
    s.roof_gable(-39.5,-20.0,-8.8,7.2,7.2,9.8,axis='u',over=0.3)   # west gabled part
    s.roof_gable(15.0,29.0,-8.8,7.2,7.2,9.8,axis='u',over=0.3)     # east gabled part
    # Original gambrel-roofed mill (north side of ell): two-pitch gambrel profile
    s.roof_gable(-20.0,15.0,-8.8,7.2,7.2,9.0,axis='u',over=0.3)    # steep lower pitch
    s.roof_gable(-20.0,15.0,-4.6,2.8,8.75,10.4,axis='u',over=0.15) # shallow upper pitch
    for u in (-10.0,5.0):  # documented elevator heads in attic (modest, flagged)
     s.box(u-1.4,u+1.4,-2.2,0.6,9.6,11.0,mat='wall')
     s.roof_gable(u-1.4,u+1.4,-2.2,0.6,11.0,11.7,axis='u',over=0.15)
    s.walls(-8.6,6.6,-30.7,-8.8,0,5.8)                              # ell south leg
    s.roof_gable(-8.6,6.6,-30.7,-8.8,5.8,8.8,axis='v',over=0.3)
    s.walls(-9.0,11.9,7.2,19.0,0,6.4)                               # mill north connector
    s.roof_gable(-9.0,11.9,7.2,19.0,6.4,9.2,axis='v',over=0.3)
    # Mill openings kept minimal, mainly attic gable ends (per text)
    for t in (0.06,0.94): s.win(((-39.5,-8.8),(29.0,-8.8)),t,1.2,7.8,9.3)
    s.win(((-8.6,-30.7),(6.6,-30.7)),0.5,1.2,6.4,8.0)
    for t in (0.3,0.7): s.win(((-39.5,-8.8),(29.0,-8.8)),t,1.6,1.2,3.2)
    s.win(((-39.5,-8.8),(29.0,-8.8)),0.62,3.2,0.2,3.6,'door')
    s.box(-6,10,-11.2,-8.8,0.9,1.25,mat='roof')                     # south loading dock
    for u in (-4,2,8): s.column(u,-11.0,0,0.9,0.14)
    # --- 1962 office, east end: stucco (trim) + steep MANSARD with flat top
    s.walls(29.0,38.7,-8.8,7.2,0,3.6,mat='trim')
    s.roof_hip(29.0,38.7,-8.8,7.2,3.6,5.5,3.4,over=0.3)
    s.box(32.2,35.5,-5.6,4.0,5.35,5.6,mat='roof')
    for t in (0.25,0.5,0.75): s.win(((38.7,-8.8),(38.7,7.2)),t,1.2,1.2,2.9)
    # --- 1929 clay-tile bungalow north of mill (accent=clay tile), end gables
    s.walls(0.0,11.9,21.0,33.3,0,3.4,mat='accent')
    s.roof_gable(0.0,11.9,21.0,33.3,3.4,5.6,axis='u',over=0.4,gable='accent')
    s.walls(2.0,9.9,19.0,21.0,0,2.6,mat='accent')                   # hipped front porch
    s.roof_hip(2.0,9.9,19.0,21.0,2.6,3.6,1.2,over=0.3)
    for u in (2.4,5.9,9.5): s.column(u,19.3,0,2.6,0.13,mat='trim')  # brick/wood columns
    for t in (0.25,0.5,0.75): s.win(((11.9,33.3),(0.0,33.3)),t,0.95,1.2,2.9)  # 3/1 windows
    for t in (0.3,0.7): s.win(((11.9,21.0),(11.9,33.3)),t,0.95,1.2,2.9)
    s.win(((2.0,21.0),(9.9,21.0)),0.5,1.1,0.2,2.4,'door')
    # --- Hipped garage/shop NW of house: white clapboard (trim), two bays west
    s.walls(-9.0,-1.0,23.0,33.3,0,3.0,mat='trim')
    s.roof_hip(-9.0,-1.0,23.0,33.3,3.0,5.0,2.4,over=0.35)
    for t in (0.28,0.72): s.win(((-9.0,33.3),(-9.0,23.0)),t,2.4,0.15,2.5,'door')
    for t in (0.35,0.65): s.win(((-1.0,33.3),(-9.0,33.3)),t,0.9,1.3,2.6)  # pair of 2/2, north

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 7.2m/total 10.4m from two milling floors+attic elevator heads; Overture height 4.06m is merged average, rejected.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

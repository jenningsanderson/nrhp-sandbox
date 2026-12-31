#!/usr/bin/env python3
"""Greene, Peter, House (83000170), Warwick, Kent County, RI.
Evidence: ca.1751 Colonial, rectangular 2.5-story gable-roofed timber-framed shingle-covered, brick center chimney, fieldstone foundation, one-story rear ell, five-bay southwest facade unornamented central doorway. Photo ph-1 facing north: dark shingle walls white trim, SW facade 5 bays, SE gable end 2 bays + attic, light centre chimney, 1-story ell/porch at rear SE.
Match: Chosen ca144a81 score 20.4 dist 19.6m area 118.8m2, nearest footprint <=25m; 13.5x8.9m NW-SE rectangle converging with SW 5-bay facade on West Shore Rd bend. Rejected c090fef9 (12.1, 27.9m, 22.8m2 shed), f91c2c9d (10.7, 29.3m), fa095fba (2.1, 37.9m). Assumptive nearest, identity provisional; rear ell absent from footprint.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -51 deg.
No procedural generator; explicit dimensions from evidence above. Final model only (stage-5 judge fix folded in; earlier stages in rounds/)."""
import sys
from pathlib import Path
REF="83000170"; NAME="Greene, Peter, House"; GERS="ca144a81-e04b-4e83-9245-fead93e33565"
ANG=-51; EAVE=6.0; TOTAL=8.9
WALL=[0.26, 0.23, 0.2]; ROOF=[0.42, 0.4, 0.38]; ACCENT=[0.14, 0.15, 0.16]; TEXTURE="clapboard"
ANCHOR=(-71.37532368, 41.71558227)
FOOTPRINTS=[
 {'gersId': 'ca144a81-e04b-4e83-9245-fead93e33565', 'version': 4, 'outline': [[-71.3752309, 41.7155594], [-71.3753328, 41.7156549], [-71.3754165, 41.7156051], [-71.3753145, 41.7155097], [-71.3752309, 41.7155594]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b7fc76c803d851c035ac4e7397db44406e47dd7305d851c06f5c6b949adb44403e78edd206d851c0e7acaaf298db4440bccd1b2705d851c042bc64d295db4440b7fc76c803d851c035ac4e7397db4440",-71.37532368,41.71558227)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing: main u -6.8..6.8 facade SW v=-4.5, rear ell NE beyond footprint
    s.walls(-6.8,6.8,-4.5,4.5,0,6.0); s.roof_gable(-6.8,6.8,-4.5,4.5,6.0,8.9,axis="u")
    s.walls(2.2,6.4,4.5,7.4,0,2.9); s.roof_gable(2.2,6.4,4.5,7.4,2.9,4.2,axis="u")  # 1-story rear ell, reduced projection (absent from footprint)
    for u in (-5.4,-2.7,2.7,5.4):
        s.win(((-6.8,-4.5),(6.8,-4.5)),(u+6.8)/13.6,0.95,1.0,3.0); s.win(((-6.8,-4.5),(6.8,-4.5)),(u+6.8)/13.6,0.95,3.8,5.7)
    s.win(((-6.8,-4.5),(6.8,-4.5)),0.5,0.95,3.8,5.7); s.win(((-6.8,-4.5),(6.8,-4.5)),0.5,1.1,0.15,2.75,"door")
    for v in (-2.2,2.2):
        s.win(((6.8,-4.5),(6.8,4.5)),(v+4.5)/9.0,0.9,1.0,3.0); s.win(((6.8,-4.5),(6.8,4.5)),(v+4.5)/9.0,0.9,3.8,5.7)
        s.win(((-6.8,4.5),(-6.8,-4.5)),(v+4.5)/9.0,0.9,3.8,5.7)
    s.win(((6.8,-4.5),(6.8,4.5)),0.5,0.75,6.5,7.9)
    for u in (3.2,5.4): s.win(((2.2,7.4),(6.4,7.4)),(u-2.2)/4.2,0.95,0.9,2.5)
    s.roof_shed_v(2.2,6.4,7.4,8.35,2.8,2.45)  # ell awning/porch roof in photo
    for u in (2.6,6.0): s.column(u,8.2,0,2.45,r=0.09)
    s.chimney(0,0,7.7,10.0,w=1.3,mat="trim")
    s.steps(((-6.8,-4.5),(6.8,-4.5)),0.5,w=1.7,top=0.4,n=3)
    s.band(-6.8,6.8,-4.5,4.5,5.75,6.02,mat="trim",off=0.09); s.band(-6.8,6.8,-4.5,4.5,0,0.55,mat="roof",off=0.06)  # fieldstone foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m/ridge 8.9m from 2.5 stories + photo; Overture h5.63 ML under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()

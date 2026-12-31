#!/usr/bin/env python3
"""Wilton Town Hall (09000254), 42 Main St., Wilton.
Evidence: NPS Text (photos embedded, viewed): 1883-84 Queen Anne town hall, rusticated Milford granite basement exposed W/S/N, common-face brick, complex gable roof hipped N/S ends slate, paneled brick chimneys, square clock tower horizontal boards standing-seam cushion roof near north end, semicircular/arched windows, Maple St (east) entrance in 2-story hip projection at tower base with pressed-brick arch, library hip projection north of entrance, auditorium south with large semicircular gable-topped windows E/W.
MATCH: assumptive fragmented: top 007659ff score31.5 dist8.5 area171.9 (south strip) + a7d7f40d score28.2 dist11.8 area99.5 (north/tower strip) align on same N-S axis between Main/Maple, modelled continuous; REJECTED eb51b574 east across Maple (218m2) and d3376a14 north separate building. Overture 2026-12-16.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 90deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000254"; NAME='Wilton Town Hall'; GERS="007659ff-e2d5-4b3c-b593-fe4117f54cd1"
ANG=90; EAVE=10.0; TOTAL=20.0
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.62, 0.6, 0.55, 1]; TEXTURE="brick"
ANCHOR=(-71.73797744999999, 42.84443137)
FOOTPRINTS=[{'gersId': '007659ff-e2d5-4b3c-b593-fe4117f54cd1', 'version': 4, 'outline': [[-71.7379758, 42.8444117], [-71.7379348, 42.8442562], [-71.7379467, 42.8442545], [-71.7379327, 42.8442015], [-71.7378345, 42.8442154], [-71.7378895, 42.8444239], [-71.7379758, 42.8444117]]}, {'gersId': 'a7d7f40d-00f2-4a4a-ab07-abfabd0ab861', 'version': 4, 'outline': [[-71.7381382, 42.84468], [-71.7380809, 42.8445703], [-71.737992, 42.8445952], [-71.7380494, 42.844705], [-71.7381382, 42.84468]]}]
UVPTS=[(-2.17, -0.13), (-19.36, -3.48), (-19.55, -2.51), (-25.41, -3.65), (-23.87, -11.67), (-0.83, -7.18), (27.48, 13.12), (15.36, 8.44), (18.11, 1.19), (30.25, 5.87)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000538fd9fe3aef51c00deebdae156c45402425e2523aef51c0fd385096106c45403baccb843aef51c01b800d88106c45408949134a3aef51c0f8dd74cb0e6c454013d731ae38ef51c0c9e30e400f6c4540f4a3e19439ef51c0fb3a1515166c4540538fd9fe3aef51c00deebdae156c4540",-71.73797744999999,42.84443137)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: massing shrunk to the two footprint strips (south strip u-24..-1,
    # north/tower strip u15..29 offset west), joined by a narrow lower link --
    # no longer a continuous 56x10m block inventing floor area between strips.
    s.walls(-24,-1,-7,0,0,10); s.roof_hip(-24,-1,-7,0,10,13.8,4.0,over=0.4)  # auditorium, hipped south end
    s.walls(15,29,2,10,0,10); s.roof_hip(15,29,2,10,10,13.4,3.5,over=0.4)  # north block, hipped north end
    s.walls(-1,15,-2.5,3,0,8.5); s.roof_gable(-1,15,-2.5,3,8.5,11.0,axis='u',over=0.3)  # narrow link
    s.walls(10,17,-5.5,-2.5,0,7); s.roof_hip(10,17,-5.5,-2.5,7,8.8,1.6,over=0.3)  # Maple St entrance projection at tower base
    # tall square board-clad clock tower near the north end, cushion roof
    s.walls(22.5,28.5,3,9,0,17.6,mat='trim'); s.band(22.5,28.5,3,9,12.7,13.0,mat='accent',off=0.08)
    s.pyramid(25.5,6,3.3,3.3,17.6,20.0); s.column(25.5,6,20.0,20.8,0.05,mat='accent')
    for seg in [((-24,-7),(-1,-7)),((-1,0),(-24,0))]:  # auditorium arched windows, regular bays
        for t in (0.14,0.32,0.5,0.68,0.86): s.win(seg,t,2.2,5.2,9.2,'arch')
        for t in (0.23,0.41,0.59,0.77): s.win(seg,t,1.1,1.0,3.2)
    for seg in [((15,2),(22.5,2)),((29,10),(15,10))]:
        for t in (0.3,0.7): s.win(seg,t,1.2,5.4,8.6,'arch'); s.win(seg,t,1.1,1.2,3.4)
    for seg in [((-1,-2.5),(10,-2.5)),((15,3),(-1,3))]:
        for t in (0.25,0.5,0.75): s.win(seg,t,1.1,4.6,7.4,'arch'); s.win(seg,t,1.0,1.2,3.2)
    s.win(((10,-5.5),(17,-5.5)),0.5,1.8,3.0,6.0,'door')
    for t in (0.2,0.8): s.win(((10,-5.5),(17,-5.5)),t,1.0,3.4,6.0,'arch')
    s.win(((-24,0),(-24,-7)),0.5,1.6,4.2,6.4,'disc'); s.win(((29,2),(29,10)),0.5,2.0,5.2,8.8,'arch')
    for seg in [((22.5,3),(28.5,3)),((28.5,9),(22.5,9)),((28.5,3),(28.5,9)),((22.5,9),(22.5,3))]:
        s.win(seg,0.5,1.7,14.8,16.6,'disc'); s.win(seg,0.5,1.3,11.8,13.8,'arch')
    s.band(-24,-1,-7,0,0,3.0,mat='accent',off=0.09); s.band(15,29,2,10,0,3.0,mat='accent',off=0.09)  # granite basement
    s.band(-24,-1,-7,0,9.5,10.0,mat='trim',off=0.1); s.band(15,29,2,10,9.5,10.0,mat='trim',off=0.1)
    s.chimney(-14,-3.5,12.0,15.2,w=1.2,mat='wall'); s.chimney(18,6,11.5,14.6,w=1.1,mat='wall')  # two paneled chimneys (was five)
    s.box(9.6,17.4,-5.8,-2.5,6.1,6.5,mat='accent')
    s.steps(((10,-5.5),(17,-5.5)),0.5,w=3.0,top=3.0,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.0m/total 20.0m from nomination form/story count + photo proportion; no Overture height used.",photo_credit="NRHP nomination / NH DHR / Mapillary CC BY-SA where noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

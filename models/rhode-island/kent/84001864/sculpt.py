#!/usr/bin/env python3
"""Knight Estate (84001864), Warwick, Kent County, RI.
Evidence: Knight Estate main house ca.1830 transitional Federal/Greek Revival, large rectangular 2.5-story wood, stone foundation, monitor-on-hip roof with balustrades, rear south wing (W early + E 1920s dining), paired brick interior chimneys main + brick end chimney rear wing, Ionic portico with roof balustrade, Ionic side porches with balustrades (1920s), quoins/dentil cornices, symmetrical five-bay north facade. Photo ph-01 NW view: white siding, dark shutters, side porch right, monitor. Outbuildings/water tower not modelled (matched main house only).
Match: Reassigned within polygon-overlap tie (all score30): chosen e75ac35d area336.9 dist115.1m from estate point, polygon-overlap 1.00; centroid (41.71730,-71.48076) converges with published main-house coordinates 41.717372,-71.480768 and plan (20.2m N block incl. side porches + south rear wing) matches text. Rejected 287955e5 (452.1m2 W complex/outbuildings), f02106a4 (100.8m2 long low S building), a7126ec8 (102.4m2). Identity: confident main house, complex estate.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="84001864"; NAME="Knight Estate"; GERS="e75ac35d-5c46-4c19-9208-f4635e07549a"
ANG=-9; EAVE=7.0; TOTAL=10.6
WALL=[0.93, 0.91, 0.86]; ROOF=[0.3, 0.3, 0.3]; ACCENT=[0.46, 0.30, 0.24]; TEXTURE="clapboard"
ANCHOR=(-71.48078644, 41.71726633)
FOOTPRINTS=[
 {'gersId': 'e75ac35d-5c46-4c19-9208-f4635e07549a', 'version': 2, 'outline': [[-71.4806294, 41.7173707], [-71.4808691, 41.7173997], [-71.4808878, 41.7173137], [-71.4808446, 41.7173085], [-71.4808614, 41.7172307], [-71.4807971, 41.717223], [-71.4808072, 41.7171765], [-71.4807614, 41.7171709], [-71.4807464, 41.71724], [-71.48066, 41.7172296], [-71.4806294, 41.7173707]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000c09fd0a1c2de51c0e7cd97cdd2db44400c8a308fc6de51c082d4dcc0d3db4440e8829fddc6de51c0833c71efd0db444053dd6d28c6de51c04852d2c3d0db444029bae46ec6de51c0f6173037cedb4440bf203361c5de51c0317898f6cddb44409beb8f8bc5de51c0d97a8670ccdb4440788b76cbc4de51c04a928c41ccdb4440dd6a8c8cc4de51c007b13385cedb4440b41f2922c3de51c091dcf52dcedb4440c09fd0a1c2de51c0e7cd97cdd2db4440",-71.48078644,41.71726633)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing: main block N, side porches E/W, rear wing S, monitor
    s.walls(-7.2,7.2,4.2,13.5,0,7.0); s.roof_hip(-7.2,7.2,4.2,13.5,7.0,9.2,3.2)
    s.walls(-3.4,3.4,6.8,11.2,8.6,10.0); s.roof_hip(-3.4,3.4,6.8,11.2,10.0,10.6,1.6)
    # stage-5: rear wing refit to footprint (SW notch cut), east middle/dining block
    s.walls(-5.5,3.7,-4.9,4.2,0,5.4); s.roof_hip(-5.5,3.7,-4.9,4.2,5.4,7.0,3.2)
    s.walls(-0.2,3.7,-10.1,-4.9,0,5.0); s.roof_hip(-0.2,3.7,-10.1,-4.9,5.0,6.4,1.6)
    s.walls(3.7,11.0,-2.4,4.2,0,5.4); s.roof_hip(3.7,11.0,-2.4,4.2,5.4,6.9,2.8)
    s.box(-9.1,-7.2,5.0,12.8,0,0.5,mat="accent"); s.box(7.2,11.0,4.6,12.8,0,0.5,mat="accent")
    # STAGE2
    for u in (-5.4,-2.7,2.7,5.4):
        s.win(((-7.2,13.5),(7.2,13.5)),(u+7.2)/14.4,1.05,1.2,3.5,mat="roof"); s.win(((-7.2,13.5),(7.2,13.5)),(u+7.2)/14.4,1.05,4.3,6.5,mat="roof")
    s.win(((-7.2,13.5),(7.2,13.5)),0.5,1.05,4.3,6.5,mat="roof"); s.win(((-7.2,13.5),(7.2,13.5)),0.5,1.5,0.5,3.2,"door",mat="roof")
    for u in (-8.15,9.1):
        for v in (6.2,8.8,11.4): s.column(u,v,0.5,3.9,r=0.17)
    s.box(-9.3,-7.0,4.8,13.0,3.9,4.25,mat="trim"); s.roof_hip(-9.3,-7.0,4.8,13.0,4.25,4.85,0.8)
    s.box(7.0,11.2,4.4,13.0,3.9,4.25,mat="trim"); s.roof_hip(7.0,11.2,4.4,13.0,4.25,4.85,0.8)
    for u in (-1.5,1.5): s.column(u,14.6,0.4,4.1,r=0.18)
    s.box(-2.4,2.4,13.5,15.0,4.1,4.45,mat="trim"); s.roof_hip(-2.4,2.4,13.5,15.0,4.45,5.1,0.7)
    for v in (-3.5,-0.5,2.5):
        s.win(((-5.5,-4.9),(-5.5,4.2)),(v+4.9)/9.1,1.0,1.1,3.2,mat="roof"); s.win(((-5.5,-4.9),(-5.5,4.2)),(v+4.9)/9.1,1.0,3.8,5.2,mat="roof")
    for v in (-8.2,-6.2):
        s.win(((3.7,-4.9),(3.7,-10.1)),(v+10.1)/5.2,1.0,1.1,3.1,mat="roof"); s.win(((3.7,-4.9),(3.7,-10.1)),(v+10.1)/5.2,1.0,3.6,4.8,mat="roof")
        s.win(((-0.2,-10.1),(-0.2,-4.9)),(v+10.1)/5.2,1.0,1.1,3.1,mat="roof"); s.win(((-0.2,-10.1),(-0.2,-4.9)),(v+10.1)/5.2,1.0,3.6,4.8,mat="roof")
    for u in (0.6,1.75,2.9):
        s.win(((-0.2,-10.1),(3.7,-10.1)),(u+0.2)/3.9,0.95,1.1,3.1,mat="roof"); s.win(((-0.2,-10.1),(3.7,-10.1)),(u+0.2)/3.9,0.95,3.6,4.8,mat="roof")
    for u in (5.2,7.4,9.6):
        s.win(((3.7,-2.4),(11.0,-2.4)),(u-3.7)/7.3,1.05,1.1,3.3,mat="roof"); s.win(((3.7,-2.4),(11.0,-2.4)),(u-3.7)/7.3,1.05,3.8,5.2,mat="roof")
    for v in (-0.8,1.2,3.2):
        s.win(((11.0,-2.4),(11.0,4.2)),(v+2.4)/6.6,1.0,1.1,3.3,mat="roof"); s.win(((11.0,-2.4),(11.0,4.2)),(v+2.4)/6.6,1.0,3.8,5.2,mat="roof")
    for u in (-2.2,0,2.2): s.win(((-3.4,11.2),(3.4,11.2)),(u+3.4)/6.8,0.8,8.85,9.8,mat="roof")
    s.chimney(-4.2,8.8,8.2,10.2,w=0.9,mat="accent"); s.chimney(4.2,8.8,8.2,10.2,w=0.9,mat="accent"); s.chimney(2.9,-9.2,5.8,7.8,w=0.85,mat="accent")
    s.steps(((-7.2,13.5),(7.2,13.5)),0.5,w=2.2,top=0.5,n=3)
    # STAGE3
    s.band(-7.2,7.2,4.2,13.5,6.7,7.02,mat="trim",off=0.1); s.band(-7.2,7.2,4.2,13.5,0,0.6,mat="accent",off=0.07)
    for u in (-5.4,-2.7,0,2.7,5.4):
        for du in (-0.78,0.78): s.box(u+du-0.2,u+du+0.2,13.42,13.58,1.2,3.5,mat="roof"); s.box(u+du-0.2,u+du+0.2,13.42,13.58,4.3,6.5,mat="roof")
    for (u0,u1,v0,v1,h) in [(-7.2,7.2,4.2,13.5,7.55),(-9.1,-7.2,5.0,12.8,4.9),(7.2,11.0,4.6,12.8,4.9),(-2.4,2.4,13.5,15.0,5.15)]:
        s.rail(((u0,v1),(u1,v1)),h-0.55,h,n=13); s.rail(((u0,v0),(u0,v1)),h-0.55,h,n=9); s.rail(((u1,v0),(u1,v1)),h-0.55,h,n=9)
    for u in (-7.2,7.2):
        for v in (4.2,13.5): s.box(u-0.24,u+0.24,v-0.24,v+0.24,0.6,6.7,mat="trim")
    # stage-5 main side walls, glazed porches, west semi-hex bay, monitor sides
    for v in (6.5,9.0,11.5):
        s.win(((7.2,4.2),(7.2,13.5)),(v-4.2)/9.3,1.4,0.6,3.4,mat="roof")  # east French doors
        s.win(((7.2,4.2),(7.2,13.5)),(v-4.2)/9.3,1.05,4.3,6.5,mat="roof")
    for v in (6.0,11.5):
        s.win(((-7.2,13.5),(-7.2,4.2)),(v-4.2)/9.3,1.05,1.2,3.5,mat="roof"); s.win(((-7.2,13.5),(-7.2,4.2)),(v-4.2)/9.3,1.05,4.3,6.5,mat="roof")
    s.prism([(-7.2,7.2),(-8.3,7.8),(-8.6,8.85),(-8.3,9.9),(-7.2,10.5)],0,3.6,mat="wall",cap="roof")
    s.win(((-8.6,8.0),(-8.6,9.7)),0.5,1.1,0.9,3.2,mat="roof")
    s.win(((-8.3,7.8),(-8.6,8.85)),0.5,0.7,0.9,3.2,mat="roof"); s.win(((-8.6,8.85),(-8.3,9.9)),0.5,0.7,0.9,3.2,mat="roof")
    s.win(((11.0,4.6),(11.0,12.8)),0.5,6.8,0.7,3.7,mat="roof")  # glazed east porch
    s.win(((-9.1,12.8),(-9.1,5.0)),0.5,6.4,0.7,3.7,mat="roof")  # glazed west porch
    for v in (6.2,8.8,11.4):
        s.box(10.94,11.06,v-0.06,v+0.06,0.6,3.8,mat="trim"); s.box(-9.16,-9.04,v-0.06,v+0.06,0.6,3.8,mat="trim")
    for v in (7.8,10.2):
        s.win(((3.4,6.8),(3.4,11.2)),(v-6.8)/4.4,0.8,8.85,9.8,mat="roof")
        s.win(((-3.4,11.2),(-3.4,6.8)),(v-6.8)/4.4,0.8,8.85,9.8,mat="roof")
    s.band(3.7,11.0,-2.4,4.2,5.12,5.42,mat="trim",off=0.08); s.band(3.7,11.0,-2.4,4.2,0,0.55,mat="accent",off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/monitor top 10.6m from 2.5 stories + monitor in photo; Overture h6.76 close to eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
